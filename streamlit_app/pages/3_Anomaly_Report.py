import sys
import os

# Dynamic path configuration
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from dashboard_utils.style_loader import draw_sidebar, format_plotly_figure, render_kpi_card
from dashboard_utils.data_loader import load_sales_data, load_anomaly_comparison, resolve_path

st.set_page_config(page_title="Anomaly Report", layout="wide")

# Draw Sidebar navigation
draw_sidebar("Anomaly Report")

st.markdown(
    """
    <div style="padding-bottom: 20px;">
        <h1 style="color: #0F172A; font-weight: 800; font-size: 32px; letter-spacing: -0.025em; margin-bottom: 8px;">Weekly Sales Anomaly Report</h1>
        <p style="color: #64748B; font-size: 15px; font-weight: 400; margin-top: 0px;">
            A comparison of global density anomalies (Isolation Forest) and local moving anomalies (rolling Z-score).
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown("---")

# Load data
df = load_sales_data()
anomaly_df = load_anomaly_comparison()

if df is None or anomaly_df is None:
    st.warning("Anomaly detection outputs were not found. Please complete Task 5 first.")
    st.stop()

# Aggregate weekly sales
weekly_sales = df.groupby('Order Date')['Sales'].sum().resample('W').sum().reset_index()
weekly_sales.columns = ['Week', 'Weekly_Sales']

# Extract counts and metrics dynamically
total_weeks = len(weekly_sales)
if_anoms = anomaly_df[anomaly_df['IF_Flag'] == 'Anomalous']
z_anoms = anomaly_df[anomaly_df['Z_Flag'] == 'Anomalous']
common_anoms = anomaly_df[(anomaly_df['IF_Flag'] == 'Anomalous') & (anomaly_df['Z_Flag'] == 'Anomalous')]

# Render KPI Cards Row
col_kpi1, col_kpi2, col_kpi3, col_kpi4 = st.columns(4)
with col_kpi1:
    render_kpi_card("Total Weekly Records", f"{total_weeks} Weeks", "Aggregate temporal points")
with col_kpi2:
    render_kpi_card("Isolation Forest Outliers", f"{len(if_anoms)} Outliers", "Global density deviations")
with col_kpi3:
    render_kpi_card("Z-Score Outliers", f"{len(z_anoms)} Outliers", "Local window deviations")
with col_kpi4:
    render_kpi_card("Common Outliers", f"{len(common_anoms)} Outliers", "Flagged by both methods")

st.markdown("<div style='height: 10px;'></div>", unsafe_allow_html=True)

# 1. Combined Anomaly Chart
with st.container(border=True):
    st.markdown(
        """
        <div style="font-size: 13px; color: #64748B; font-weight: 600; text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 12px;">
            Agreement of Anomaly Detection Methods
        </div>
        """, 
        unsafe_allow_html=True
    )
    
    fig_comb = go.Figure()
    
    # Weekly sales line
    fig_comb.add_trace(go.Scatter(
        x=weekly_sales['Week'],
        y=weekly_sales['Weekly_Sales'],
        mode='lines',
        name='Weekly Sales',
        line=dict(color='#2b5c8f', width=1.5),
        opacity=0.4
    ))

    # Isolation Forest anomalies
    if_anoms = anomaly_df[anomaly_df['IF_Flag'] == 'Anomalous']
    fig_comb.add_trace(go.Scatter(
        x=if_anoms['Week'],
        y=if_anoms['Weekly_Sales'],
        mode='markers',
        name='Isolation Forest',
        marker=dict(color='red', size=8, symbol='circle')
    ))

    # Z-Score anomalies
    z_anoms = anomaly_df[anomaly_df['Z_Flag'] == 'Anomalous']
    fig_comb.add_trace(go.Scatter(
        x=z_anoms['Week'],
        y=z_anoms['Weekly_Sales'],
        mode='markers',
        name='Z-Score (|Z| > 2)',
        marker=dict(color='darkorange', size=8, symbol='x')
    ))

    fig_comb.update_layout(
        title="Weekly Sales Trend & Flagged Anomalies",
        xaxis_title="Date",
        yaxis_title="Sales ($)",
        hovermode="x unified"
    )
    format_plotly_figure(fig_comb)
    st.plotly_chart(fig_comb, use_container_width=True)

# Expanders for individual charts inside card containers
col_charts1, col_charts2 = st.columns(2)

with col_charts1:
    with st.container(border=True):
        with st.expander("Show Isolation Forest Outlier Plot", expanded=False):
            fig_if = go.Figure()
            fig_if.add_trace(go.Scatter(
                x=weekly_sales['Week'],
                y=weekly_sales['Weekly_Sales'],
                mode='lines',
                name='Weekly Sales',
                line=dict(color='#2b5c8f', width=1.5),
                opacity=0.6
            ))
            fig_if.add_trace(go.Scatter(
                x=if_anoms['Week'],
                y=if_anoms['Weekly_Sales'],
                mode='markers',
                name='Isolation Forest',
                marker=dict(color='red', size=8, symbol='circle')
            ))
            fig_if.update_layout(xaxis_title="Date", yaxis_title="Sales ($)")
            format_plotly_figure(fig_if)
            st.plotly_chart(fig_if, use_container_width=True)

with col_charts2:
    with st.container(border=True):
        with st.expander("Show Rolling Z-Score Outlier Plot", expanded=False):
            fig_z = go.Figure()
            fig_z.add_trace(go.Scatter(
                x=weekly_sales['Week'],
                y=weekly_sales['Weekly_Sales'],
                mode='lines',
                name='Weekly Sales',
                line=dict(color='#2b5c8f', width=1.5),
                opacity=0.6
            ))
            fig_z.add_trace(go.Scatter(
                x=z_anoms['Week'],
                y=z_anoms['Weekly_Sales'],
                mode='markers',
                name='Z-Score',
                marker=dict(color='darkorange', size=8, symbol='x')
            ))
            fig_z.update_layout(xaxis_title="Date", yaxis_title="Sales ($)")
            format_plotly_figure(fig_z)
            st.plotly_chart(fig_z, use_container_width=True)

st.markdown("<div style='height: 10px;'></div>", unsafe_allow_html=True)

# Data Table & Downloader
with st.container(border=True):
    col_lbl, col_btn = st.columns([3, 1])
    with col_lbl:
        st.markdown(
            """
            <div style="font-size: 13px; color: #64748B; font-weight: 600; text-transform: uppercase; letter-spacing: 0.05em; padding-top: 8px;">
                Anomaly Log & Comparison Table
            </div>
            """, 
            unsafe_allow_html=True
        )
    with col_btn:
        try:
            with open(resolve_path('outputs/anomalies/anomaly_comparison.csv'), 'r') as f:
                csv_data = f.read()
            st.download_button(
                label="Download Comparison CSV",
                data=csv_data,
                file_name="anomaly_comparison.csv",
                mime="text/csv",
                use_container_width=True
            )
        except Exception as e:
            st.error(f"Error loading download file: {e}")

    # Format output table for presentation
    table_display = anomaly_df.copy()
    table_display['Week'] = table_display['Week'].dt.strftime('%Y-%m-%d')
    table_display['Weekly_Sales'] = table_display['Weekly_Sales'].apply(lambda x: f"${x:,.2f}")
    
    st.dataframe(table_display, use_container_width=True)
