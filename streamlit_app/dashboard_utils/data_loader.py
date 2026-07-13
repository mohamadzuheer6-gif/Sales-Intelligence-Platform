import os
import pandas as pd
import streamlit as st

def get_project_root():
    # Resolves the absolute path to the project root directory
    current_file = os.path.abspath(__file__)
    # Go up two levels from streamlit_app/utils/data_loader.py to workspace root
    root = os.path.dirname(os.path.dirname(os.path.dirname(current_file)))
    return root

def resolve_path(relative_path):
    # Returns the absolute path by combining project root with relative path
    return os.path.join(get_project_root(), relative_path)

@st.cache_data
def load_sales_data():
    # Loads and pre-processes Superstore sales data
    path = resolve_path('data/train.csv')
    if not os.path.exists(path):
        return None
    df = pd.read_csv(path)
    df['Order Date'] = pd.to_datetime(df['Order Date'], format='%d/%m/%Y')
    df['Ship Date'] = pd.to_datetime(df['Ship Date'], format='%d/%m/%Y')
    df['Year'] = df['Order Date'].dt.year
    df['Month'] = df['Order Date'].dt.month
    df['Month Name'] = df['Order Date'].dt.strftime('%B')
    df['Quarter'] = df['Order Date'].dt.quarter
    return df

@st.cache_data
def load_segment_forecasts():
    # Loads segment forecasting CSV from Task 4
    path = resolve_path('outputs/forecasts/task4_segment_forecasts.csv')
    if not os.path.exists(path):
        return None
    return pd.read_csv(path)

@st.cache_data
def load_anomaly_comparison():
    # Loads anomaly comparison CSV from Task 5
    path = resolve_path('outputs/anomalies/anomaly_comparison.csv')
    if not os.path.exists(path):
        return None
    df = pd.read_csv(path)
    df['Week'] = pd.to_datetime(df['Week'])
    return df

@st.cache_data
def load_subcategory_clusters():
    # Loads subcategory clusters CSV from Task 6
    path = resolve_path('outputs/clustering/subcategory_clusters.csv')
    if not os.path.exists(path):
        return None
    return pd.read_csv(path)

@st.cache_data
def load_cluster_summary():
    # Loads cluster profiles summary CSV from Task 6
    path = resolve_path('outputs/clustering/cluster_summary.csv')
    if not os.path.exists(path):
        return None
    return pd.read_csv(path)
