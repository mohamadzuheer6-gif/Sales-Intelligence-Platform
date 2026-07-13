import streamlit as st
import sys
import os

# Dynamic path configuration
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dashboard_utils.style_loader import draw_sidebar

# ── Define all pages using st.Page (suppresses automatic pages/ discovery) ──
pg_home     = st.Page("pages/home.py",                    title="Home",                    default=True)
pg_sales    = st.Page("pages/1_Sales_Overview.py",        title="Sales Overview")
pg_forecast = st.Page("pages/2_Forecast_Explorer.py",     title="Forecast Explorer")
pg_anomaly  = st.Page("pages/3_Anomaly_Report.py",        title="Anomaly Report")
pg_demand   = st.Page("pages/4_Product_Demand_Segments.py", title="Demand Segments")

# ── Hand navigation control entirely to st.navigation ──
# This replaces Streamlit's automatic pages/ folder nav with zero default UI
pg = st.navigation(
    [pg_home, pg_sales, pg_forecast, pg_anomaly, pg_demand],
    position="hidden"   # hides the built-in nav bar entirely; our sidebar replaces it
)

pg.run()
