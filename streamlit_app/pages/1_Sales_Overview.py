import sys
import os

# Dynamic path configuration
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import streamlit as st
import pandas as pd
import plotly.express as px
from dashboard_utils.style_loader import draw_sidebar, render_kpi_card, format_plotly_figure
from dashboard_utils.data_loader import load_sales_data

st.set_page_config(page_title="Sales Overview", layout="wide")

# Draw Sidebar navigation
draw_sidebar("Sales Overview")

st.markdown(
    """
    <div style="padding-bottom: 20px;">
        <h1 style="color: #0F172A; font-weight: 800; font-size: 32px; letter-spacing: -0.025em; margin-bottom: 8px;">Historical Sales Overview</h1>
        <p style="color: #64748B; font-size: 15px; font-weight: 400; margin-top: 0px;">
            A deep-dive visualization of transaction counts, customer counts, and category breakdowns.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown("---")

# Load data
df = load_sales_data()

if df is None:
    st.error("Superstore sales dataset was not found. Please verify that 'data/train.csv' exists.")
    st.stop()

# Initialize session state for reset counter
if 'reset_counter' not in st.session_state:
    st.session_state.reset_counter = 0

# Unique options lists
years = sorted(df['Year'].unique())
regions = sorted(df['Region'].unique())
categories = sorted(df['Category'].unique())

# Dynamic keys based on reset counter
years_key = f"years_select_{st.session_state.reset_counter}"
regions_key = f"regions_select_{st.session_state.reset_counter}"
categories_key = f"categories_select_{st.session_state.reset_counter}"

# Initialize session state default values BEFORE widgets are instantiated to prevent warnings
if years_key not in st.session_state:
    st.session_state[years_key] = ["All"]
if regions_key not in st.session_state:
    st.session_state[regions_key] = ["All"]
if categories_key not in st.session_state:
    st.session_state[categories_key] = ["All"]

# Helper to check and apply "All" option adjustments
def check_filter_adjustment(key, options):
    prev_key = f"prev_{key}"
    if prev_key not in st.session_state:
        st.session_state[prev_key] = ["All"]
    
    current_sel = st.session_state.get(key, ["All"])
    prev_sel = st.session_state[prev_key]
    
    if current_sel != prev_sel:
        adjusted = None
        # If "All" was newly added
        if "All" in current_sel and "All" not in prev_sel:
            adjusted = ["All"]
        # If "All" was already there and other items were added
        elif "All" in current_sel and len(current_sel) > 1:
            adjusted = [x for x in current_sel if x != "All"]
        # If they manually selected all individual options
        elif "All" not in current_sel and len(current_sel) == len(options):
            adjusted = ["All"]
            
        if adjusted is not None:
            st.session_state[key] = adjusted
            st.session_state[prev_key] = adjusted
            st.rerun()
        else:
            st.session_state[prev_key] = current_sel

# Run adjustments on session state values if key exists
if years_key in st.session_state:
    check_filter_adjustment(years_key, years)
if regions_key in st.session_state:
    check_filter_adjustment(regions_key, regions)
if categories_key in st.session_state:
    check_filter_adjustment(categories_key, categories)

# Filter Panel inside main content
with st.container(border=True):
    col_f1, col_f2, col_f3, col_reset = st.columns([1, 1, 1, 0.4])
    
    with col_f1:
        selected_years = st.multiselect("Year", options=["All"] + years, key=years_key)
    with col_f2:
        selected_regions = st.multiselect("Region", options=["All"] + regions, key=regions_key)
    with col_f3:
        selected_categories = st.multiselect("Category", options=["All"] + categories, key=categories_key)
    with col_reset:
        st.markdown("<div style='height: 24px;'></div>", unsafe_allow_html=True)
        if st.button("Reset", use_container_width=True):
            st.session_state.reset_counter += 1
            st.rerun()

# Map "All" option to actual lists for filtering
filtered_years = years if "All" in selected_years else selected_years
filtered_regions = regions if "All" in selected_regions else selected_regions
filtered_categories = categories if "All" in selected_categories else selected_categories

# Apply filters
filtered_df = df[
    df['Year'].isin(filtered_years) & 
    df['Region'].isin(filtered_regions) & 
    df['Category'].isin(filtered_categories)
]

# Check if filtered data is empty
if filtered_df.empty:
    st.warning("No data matches the selected filter configuration. Please adjust your selections.")
    st.stop()

# KPI Cards using Custom HTML/CSS
total_sales = filtered_df['Sales'].sum()
total_orders = filtered_df['Order ID'].nunique()
unique_customers = filtered_df['Customer ID'].nunique()
num_categories = filtered_df['Category'].nunique()

col1, col2, col3, col4 = st.columns(4)

with col1:
    render_kpi_card("Total Sales", f"${total_sales:,.2f}", "Cumulative filtered revenue")
with col2:
    render_kpi_card("Total Orders", f"{total_orders:,}", "Unique transactional purchases")
with col3:
    render_kpi_card("Unique Customers", f"{unique_customers:,}", "Active consumer database")
with col4:
    render_kpi_card("Product Categories", f"{num_categories}", "Core market divisions")

st.markdown("<div style='height: 20px;'></div>", unsafe_allow_html=True)

# Visualizations grid
chart_col1, chart_col2 = st.columns(2)

with chart_col1:
    with st.container(border=True):
        # 1. Total Sales by Year
        sales_by_year = filtered_df.groupby('Year')['Sales'].sum().reset_index()
        sales_by_year['Sales_Text'] = sales_by_year['Sales'].apply(lambda x: f"${x:,.0f}")
        fig_year = px.bar(
            sales_by_year, 
            x='Year', 
            y='Sales', 
            title="Total Sales by Year",
            text='Sales_Text',
            labels={'Sales': 'Sales ($)'},
            color_discrete_sequence=['#2b5c8f']
        )
        fig_year.update_traces(textposition='outside')
        fig_year.update_layout(xaxis_type='category', yaxis_title="Sales ($)")
        format_plotly_figure(fig_year)
        st.plotly_chart(fig_year, use_container_width=True)

    with st.container(border=True):
        # 3. Sales share by Region
        sales_by_region = filtered_df.groupby('Region')['Sales'].sum().reset_index()
        fig_region = px.pie(
            sales_by_region, 
            values='Sales', 
            names='Region', 
            hole=0.4, 
            title="Sales Distribution by Region",
            color_discrete_sequence=px.colors.qualitative.Prism
        )
        format_plotly_figure(fig_region)
        st.plotly_chart(fig_region, use_container_width=True)

with chart_col2:
    with st.container(border=True):
        # 2. Monthly Sales Trend
        monthly_sales_agg = filtered_df.set_index('Order Date').resample('MS')['Sales'].sum().reset_index()
        fig_trend = px.line(
            monthly_sales_agg, 
            x='Order Date', 
            y='Sales', 
            title="Monthly Sales Trend",
            labels={'Sales': 'Sales ($)', 'Order Date': 'Date'},
            markers=True,
            color_discrete_sequence=['#e67e22']
        )
        fig_trend.update_layout(xaxis_title="Date", yaxis_title="Sales ($)")
        format_plotly_figure(fig_trend)
        st.plotly_chart(fig_trend, use_container_width=True)

    with st.container(border=True):
        # 4. Sales by Category
        sales_by_cat = filtered_df.groupby('Category')['Sales'].sum().reset_index()
        sales_by_cat['Sales_Text'] = sales_by_cat['Sales'].apply(lambda x: f"${x:,.0f}")
        fig_cat = px.bar(
            sales_by_cat, 
            x='Category', 
            y='Sales', 
            title="Sales by Product Category",
            text='Sales_Text',
            labels={'Sales': 'Sales ($)'},
            color='Category',
            color_discrete_sequence=px.colors.qualitative.Safe
        )
        fig_cat.update_traces(textposition='outside')
        format_plotly_figure(fig_cat)
        st.plotly_chart(fig_cat, use_container_width=True)
