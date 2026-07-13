import sys
import os

# Dynamic path configuration
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from dashboard_utils.style_loader import draw_sidebar, render_kpi_card, format_plotly_figure
from dashboard_utils.data_loader import load_sales_data, load_segment_forecasts

st.set_page_config(page_title="Forecast Explorer", layout="wide")

# Draw Sidebar navigation
draw_sidebar("Forecast Explorer")

st.markdown(
    """
    <div style="padding-bottom: 20px;">
        <h1 style="color: #0F172A; font-weight: 800; font-size: 32px; letter-spacing: -0.025em; margin-bottom: 8px;">Segment Demand Forecast Explorer</h1>
        <p style="color: #64748B; font-size: 15px; font-weight: 400; margin-top: 0px;">
            Interactive projections extending historical monthly sales with a 3-month future forecast.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown("---")

# Load data
df = load_sales_data()
forecast_df = load_segment_forecasts()

if df is None or forecast_df is None:
    st.warning("Forecast outputs were not found. Please complete Task 4 first.")
    st.stop()

# Horizontal Filter Deck at the top
with st.container(border=True):
    st.markdown(
        """
        <div style="font-size: 13px; color: #64748B; font-weight: 600; text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 12px;">
            Forecast Configuration
        </div>
        """, 
        unsafe_allow_html=True
    )
    col_f1, col_f2, col_f3 = st.columns(3)
    
    with col_f1:
        forecast_type = st.selectbox("Forecast Dimension", options=["Category", "Region"])
    with col_f2:
        if forecast_type == "Category":
            segment_options = ["All", "Furniture", "Office Supplies", "Technology"]
        else:
            segment_options = ["All", "East", "West"]
        selected_segment = st.selectbox("Select Segment", options=segment_options)
    with col_f3:
        horizon = st.slider("Forecast Horizon (Months)", min_value=1, max_value=3, value=3)

# 1. Aggregate Historical Sales for selected segment
if selected_segment == "All":
    if forecast_type == "Category":
        hist_df = df[df['Category'].isin(["Furniture", "Office Supplies", "Technology"])]
    else:
        hist_df = df[df['Region'].isin(["East", "West"])]
else:
    if forecast_type == "Category":
        hist_df = df[df['Category'] == selected_segment]
    else:
        hist_df = df[df['Region'] == selected_segment]

# Resample to Month Start and reindex to 48 months
full_idx = pd.date_range(start='2015-01-01', end='2018-12-01', freq='MS')
monthly_hist = hist_df.set_index('Order Date').resample('MS')['Sales'].sum().reindex(full_idx, fill_value=0.0)

# 2. Extract Forecast Values
if selected_segment == "All":
    sub_segments = [s for s in segment_options if s != "All"]
    rows = forecast_df[forecast_df['Segment'].isin(sub_segments)]
    forecast_month1 = rows['Forecast Month 1 (Jan)'].sum()
    forecast_month2 = rows['Forecast Month 2 (Feb)'].sum()
    forecast_month3 = rows['Forecast Month 3 (Mar)'].sum()
    forecast_vals = [forecast_month1, forecast_month2, forecast_month3][:horizon]
else:
    row = forecast_df[forecast_df['Segment'] == selected_segment]
    if row.empty:
        st.error(f"Could not find forecast values for segment '{selected_segment}' in the exported outputs.")
        st.stop()
    forecast_month1 = row['Forecast Month 1 (Jan)'].values[0]
    forecast_month2 = row['Forecast Month 2 (Feb)'].values[0]
    forecast_month3 = row['Forecast Month 3 (Mar)'].values[0]
    forecast_vals = [forecast_month1, forecast_month2, forecast_month3][:horizon]

# Forecast dates are Jan, Feb, Mar 2019
forecast_dates = pd.date_range(start='2019-01-01', periods=horizon, freq='MS')
forecast_series = pd.Series(forecast_vals, index=forecast_dates)

# KPI Cards Row
kpi_col1, kpi_col2, kpi_col3, kpi_col4 = st.columns(4)
with kpi_col1:
    render_kpi_card("Best Forecast Model", "Prophet", "Selected production framework")
with kpi_col2:
    render_kpi_card("Mean Absolute Error (MAE)", "$20,296.01", "Overall average absolute deviation")
with kpi_col3:
    render_kpi_card("Root Mean Squared Error (RMSE)", "$22,572.29", "Penalizes larger forecast errors")
with kpi_col4:
    render_kpi_card("Forecast Horizon", f"{horizon} Month(s)", "Future projection range")

st.markdown("<div style='height: 10px;'></div>", unsafe_allow_html=True)

# Plotly Overlaid Chart wrapped in a container card
with st.container(border=True):
    fig = go.Figure()

    # Historical Line
    fig.add_trace(go.Scatter(
        x=monthly_hist.index,
        y=monthly_hist.values,
        mode='lines+markers',
        name='Historical Sales',
        line=dict(color='#2b5c8f', width=2.5)
    ))

    # Forecast Line (Connect to December 2018)
    conn_x = [monthly_hist.index[-1]] + list(forecast_series.index)
    conn_y = [monthly_hist.values[-1]] + list(forecast_series.values)

    fig.add_trace(go.Scatter(
        x=conn_x,
        y=conn_y,
        mode='lines+markers',
        name='Future Forecast',
        line=dict(color='#e74c3c', width=2.5, dash='dash')
    ))

    fig.update_layout(
        title=f"Future Sales Projections: {selected_segment} Segment ({forecast_type})",
        xaxis_title="Date",
        yaxis_title="Sales ($)",
        hovermode="x unified"
    )
    format_plotly_figure(fig)
    st.plotly_chart(fig, use_container_width=True)

# Bottom Section: Table takes full width
with st.container(border=True):
    st.markdown(
        """
        <div style="font-size: 13px; color: #64748B; font-weight: 600; text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 12px;">
            Forecast Projections Log
        </div>
        """, 
        unsafe_allow_html=True
    )
    forecast_table_df = pd.DataFrame({
        'Month': [d.strftime('%B %Y') for d in forecast_dates],
        'Forecasted Sales': [f"${v:,.2f}" for v in forecast_vals]
    })
    st.dataframe(forecast_table_df, use_container_width=True)

    if horizon == 3:
        if selected_segment == "All":
            g_val = ((forecast_month3 - forecast_month1) / forecast_month1) * 100 if forecast_month1 != 0 else 0.0
        else:
            g_val = row['Growth %'].values[0]
        st.markdown(
            f"""
            <div style="background-color: #F8FAFC; border: 1px solid #E2E8F0; padding: 12px; border-radius: 8px; margin-top: 10px;">
                <span style="font-size: 13px; color: #64748B; font-weight: 500;">Horizon Net Growth Rate (Jan vs Mar):</span>
                <span style="font-size: 14px; font-weight: 700; color: {'#27ae60' if g_val >= 0 else '#c0392b'}; margin-left: 4px;">{g_val:+.2f}%</span>
            </div>
            """,
            unsafe_allow_html=True
        )
