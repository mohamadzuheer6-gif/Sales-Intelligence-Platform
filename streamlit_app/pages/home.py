import streamlit as st
import sys
import os

# Dynamic path configuration
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from dashboard_utils.style_loader import draw_sidebar

st.set_page_config(page_title="Sales Intelligence Platform", layout="wide")

# Render Custom Sidebar Navigation
draw_sidebar("Home")

# Main Container header
st.markdown(
    """
    <div style="padding-bottom: 20px;">
        <h1 style="color: #0F172A; font-weight: 800; font-size: 32px; letter-spacing: -0.025em; margin-bottom: 8px;">Sales Intelligence Platform</h1>
        <p style="color: #64748B; font-size: 16px; font-weight: 400; margin-top: 0px;">
            An end-to-end sales analysis, anomalies detection, and time-series forecasting platform.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown("---")

# 2x2 Navigation Card Grid
col1, col2 = st.columns(2)

with col1:
    with st.container(border=True):
        st.markdown(
            """
            <div style="margin-bottom: 12px;">
                <span style="font-size: 18px; font-weight: 700; color: #0F172A; vertical-align: middle;">Sales Overview</span>
            </div>
            <p style="color: #64748B; font-size: 13px; line-height: 1.5; min-height: 50px; margin-bottom: 20px;">
                Explore historical sales trends, annual performance breakdowns, regional distribution, and filter transactional details across product categories and time.
            </p>
            """,
            unsafe_allow_html=True
        )
        if st.button("Open Sales Overview", key="home_sales", use_container_width=True, type="primary"):
            st.switch_page("pages/1_Sales_Overview.py")

with col2:
    with st.container(border=True):
        st.markdown(
            """
            <div style="margin-bottom: 12px;">
                <span style="font-size: 18px; font-weight: 700; color: #0F172A; vertical-align: middle;">Forecast Explorer</span>
            </div>
            <p style="color: #64748B; font-size: 13px; line-height: 1.5; min-height: 50px; margin-bottom: 20px;">
                Inspect 3-month future demand projections built using our production Prophet forecasting models. Drill down by category/region and customize horizons.
            </p>
            """,
            unsafe_allow_html=True
        )
        if st.button("Open Forecast Explorer", key="home_forecast", use_container_width=True, type="primary"):
            st.switch_page("pages/2_Forecast_Explorer.py")

col3, col4 = st.columns(2)

with col3:
    with st.container(border=True):
        st.markdown(
            """
            <div style="margin-bottom: 12px;">
                <span style="font-size: 18px; font-weight: 700; color: #0F172A; vertical-align: middle;">Anomaly Report</span>
            </div>
            <p style="color: #64748B; font-size: 13px; line-height: 1.5; min-height: 50px; margin-bottom: 20px;">
                Review historical weekly sales outliers. Compare Isolation Forest (global density) and rolling Z-score (local window) anomalies. Download tabular logs.
            </p>
            """,
            unsafe_allow_html=True
        )
        if st.button("Open Anomaly Report", key="home_anomalies", use_container_width=True, type="primary"):
            st.switch_page("pages/3_Anomaly_Report.py")

with col4:
    with st.container(border=True):
        st.markdown(
            """
            <div style="margin-bottom: 12px;">
                <span style="font-size: 18px; font-weight: 700; color: #0F172A; vertical-align: middle;">Product Demand Segments</span>
            </div>
            <p style="color: #64748B; font-size: 13px; line-height: 1.5; min-height: 50px; margin-bottom: 20px;">
                Analyze product sub-category profiles using K-Means clustering. View dynamic 2D PCA projections and review specific stocking guidelines.
            </p>
            """,
            unsafe_allow_html=True
        )
        if st.button("Open Demand Segments", key="home_segments", use_container_width=True, type="primary"):
            st.switch_page("pages/4_Product_Demand_Segments.py")

st.markdown("---")
st.markdown(
    """
    <div style="background-color: #F8FAFC; border: 1px solid #E2E8F0; padding: 20px; border-radius: 12px;">
        <h4 style="color: #0F172A; font-weight: 700; margin-top: 0px; margin-bottom: 8px; font-size: 14px;">Platform Methodology</h4>
        <p style="color: #64748B; font-size: 13px; line-height: 1.6; margin-bottom: 0px;">
            This system aggregates transactional sales metrics from the primary Superstore dataset. All forecasts are pre-computed using historical data splits to maintain sub-second loading speeds. The clustering engine uses K-Means (K=4) mapped to principal components for spatial validation.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)
