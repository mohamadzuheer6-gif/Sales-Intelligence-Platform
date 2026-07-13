import sys
import os

# Dynamic path configuration
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import streamlit as st
import pandas as pd
import plotly.express as px
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from dashboard_utils.style_loader import draw_sidebar, format_plotly_figure, render_kpi_card
from dashboard_utils.data_loader import load_subcategory_clusters, load_cluster_summary, resolve_path

st.set_page_config(page_title="Product Demand Segments", layout="wide")

# Draw Sidebar navigation
draw_sidebar("Demand Segments")

def render_insight_card(title, description, action):
    """Renders a polished, equal-height insight card container using raw HTML/CSS matching the KPI design."""
    st.markdown(f"""
        <div class="kpi-card" style="
            background-color: #FFFFFF;
            border: 1px solid #E2E8F0;
            padding: 20px;
            border-radius: 12px;
            box-shadow: 0 1px 3px 0 rgba(0, 0, 0, 0.05);
            display: flex;
            flex-direction: column;
            justify-content: space-between;
            transition: all 0.2s ease-in-out;
            height: 100%;
        ">
            <div>
                <div style="font-size: 14px; font-weight: 700; color: #0F172A; margin-bottom: 8px;">
                    {title}
                </div>
                <div style="font-size: 12px; color: #64748B; line-height: 1.5; margin-bottom: 12px;">
                    {description}
                </div>
            </div>
            <div style="font-size: 11px; font-weight: 600; color: #2b5c8f; border-top: 1px solid #F1F5F9; padding-top: 10px; text-transform: uppercase; letter-spacing: 0.05em;">
                {action}
            </div>
        </div>
    """, unsafe_allow_html=True)

st.markdown(
    """
    <div style="padding-bottom: 20px;">
        <h1 style="color: #0F172A; font-weight: 800; font-size: 32px; letter-spacing: -0.025em; margin-bottom: 8px;">Product Demand Segmentation</h1>
        <p style="color: #64748B; font-size: 15px; font-weight: 400; margin-top: 0px;">
            Analyzing demand structures using K-Means clustering and PCA coordinates projection.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown("---")

# Load data
sub_clusters = load_subcategory_clusters()
cluster_summary = load_cluster_summary()

if sub_clusters is None or cluster_summary is None:
    st.warning("Product demand clustering outputs were not found. Please complete Task 6 first.")
    st.stop()

# Extract counts and metrics dynamically
total_subs = len(sub_clusters)
num_clusters = sub_clusters['Cluster'].nunique()

# Cache the fitting of PCA resources
@st.cache_resource
def get_pca_projection(df_data, feature_cols):
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(df_data[feature_cols])
    pca_obj = PCA(n_components=2, random_state=42)
    X_pca_coords = pca_obj.fit_transform(X_scaled)
    return pca_obj, X_pca_coords

features = ['Total_Sales', 'YoY_Growth_Rate', 'Sales_Volatility', 'AOV']
pca, X_pca = get_pca_projection(sub_clusters, features)

explained_variance = (
    pca.explained_variance_ratio_[0]
    + pca.explained_variance_ratio_[1]
) * 100

# Render KPI Cards Row
col_kpi1, col_kpi2, col_kpi3, col_kpi4, col_kpi5 = st.columns(5)
with col_kpi1:
    render_kpi_card("Total Sub-Categories", f"{total_subs} Categories", "Aggregated retail inventory")
with col_kpi2:
    render_kpi_card("Number of Clusters", f"{num_clusters} Clusters", "K-Means demand segmentation")
with col_kpi3:
    render_kpi_card("Highest Revenue Cluster", "High Volume, Stable Demand", "Cluster 2 centroid matches")
with col_kpi4:
    render_kpi_card("Fastest Growing Cluster", "High Growth Demand", "Cluster 3 centroid matches")
with col_kpi5:
    render_kpi_card(
        "Explained Variance", 
        f"{explained_variance:.1f}%", 
        "Captured by PC1 & PC2", 
        tooltip="Shows how much of the original data variability is preserved after reducing the feature space to two principal components. Higher values indicate that the PCA visualization represents the original data more accurately."
    )

st.markdown("<div style='height: 15px;'></div>", unsafe_allow_html=True)

# Extract centroid properties dynamically for Segment Insights
row_0 = cluster_summary[cluster_summary['Cluster'] == 0].iloc[0]
row_1 = cluster_summary[cluster_summary['Cluster'] == 1].iloc[0]
row_2 = cluster_summary[cluster_summary['Cluster'] == 2].iloc[0]
row_3 = cluster_summary[cluster_summary['Cluster'] == 3].iloc[0]

st.markdown(
    """
    <div style="font-size: 13px; color: #64748B; font-weight: 600; text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 12px;">
        Segment Action Items & Insights
    </div>
    """,
    unsafe_allow_html=True
)

col_ins1, col_ins2, col_ins3, col_ins4 = st.columns(4)
with col_ins1:
    render_insight_card(
        "High Value Products",
        f"Premium segment featuring a high AOV of ${row_0['AOV']:,.2f} and absolute sales volatility of {row_0['Sales_Volatility']:,.0f}.",
        "Recommended Action: Stock dynamically and monitor high-ticket volatility"
    )
with col_ins2:
    render_insight_card(
        "Niche Products",
        f"Baseline segment averaging ${row_1['Total_Sales']:,.2f} in sales and low average order values (${row_1['AOV']:,.2f}).",
        "Recommended Action: Replenish stock cautiously and monitor baseline volumes"
    )
with col_ins3:
    render_insight_card(
        "Stable Demand",
        f"High volume revenue drivers averaging ${row_2['Total_Sales']:,.2f} in sales with low volatility and stable patterns.",
        "Recommended Action: Maintain robust inventory levels to support regular demand"
    )
with col_ins4:
    render_insight_card(
        "Growing Demand",
        f"Rapidly expanding catalog segment showing a YoY growth rate of {row_3['YoY_Growth_Rate']:.1f}% and sales of ${row_3['Total_Sales']:,.2f}.",
        "Recommended Action: Expand market reach and scale stock to support growth"
    )

st.markdown("<div style='height: 20px;'></div>", unsafe_allow_html=True)

# 1. PCA Cluster Scatter Plot wrapped in a card container
with st.container(border=True):
    st.markdown(
        """
        <div style="font-size: 13px; color: #64748B; font-weight: 600; text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 12px;">
            2D Projection of Demand Segments (PCA)
        </div>
        """, 
        unsafe_allow_html=True
    )
    
    pca_df = pd.DataFrame(X_pca, columns=['PCA1', 'PCA2'])
    pca_df['Sub-Category'] = sub_clusters['Sub-Category']
    pca_df['Cluster'] = sub_clusters['Cluster']
    pca_df['Business_Label'] = sub_clusters['Business_Label']
    pca_df['Total_Sales'] = sub_clusters['Total_Sales']
    pca_df['Total_Sales_Str'] = sub_clusters['Total_Sales'].apply(lambda x: f"${x:,.2f}")
    pca_df['YoY_Growth_Rate_Str'] = sub_clusters['YoY_Growth_Rate'].apply(lambda x: f"{x:+.1f}%")
    pca_df['Sales_Volatility_Str'] = sub_clusters['Sales_Volatility'].apply(lambda x: f"{x:,.1f}")
    pca_df['AOV_Str'] = sub_clusters['AOV'].apply(lambda x: f"${x:,.2f}")

    # Build responsive bubble chart with proportional sizes and detailed tooltips
    fig = px.scatter(
        pca_df,
        x='PCA1',
        y='PCA2',
        color='Business_Label',
        size='Total_Sales',
        size_max=35,
        text='Sub-Category',
        hover_name='Sub-Category',
        labels={
            'Business_Label': 'Demand Segment',
            'Cluster': 'Cluster ID',
            'Total_Sales_Str': 'Total Sales',
            'YoY_Growth_Rate_Str': 'YoY Growth Rate',
            'Sales_Volatility_Str': 'Volatility',
            'AOV_Str': 'Average Order Value'
        },
        hover_data={
            'PCA1': False,
            'PCA2': False,
            'Sub-Category': False,
            'Business_Label': True,
            'Cluster': True,
            'Total_Sales_Str': True,
            'YoY_Growth_Rate_Str': True,
            'Sales_Volatility_Str': True,
            'AOV_Str': True
        },
        color_discrete_sequence=['#2b5c8f', '#27ae60', '#e67e22', '#c0392b']
    )
    
    fig.update_traces(
        textposition='top center', 
        marker=dict(line=dict(width=1, color='#475569')),
        selector=dict(type='scatter')
    )
    
    fig.update_layout(
        title="Sub-Category PCA Dimensionality Reduction",
        xaxis_title="Principal Component 1",
        yaxis_title="Principal Component 2",
        legend_title="Demand Segment",
        margin=dict(t=50, b=40, l=40, r=20)
    )
    format_plotly_figure(fig)
    st.plotly_chart(fig, use_container_width=True)

st.markdown("<div style='height: 10px;'></div>", unsafe_allow_html=True)

# 2. Cluster Profiles Summary wrapped in a card container
with st.container(border=True):
    st.markdown(
        """
        <div style="font-size: 13px; color: #64748B; font-weight: 600; text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 12px;">
            Cluster Centroid Profiles
        </div>
        """, 
        unsafe_allow_html=True
    )
    summary_display = cluster_summary.copy()
    summary_display['Total_Sales'] = summary_display['Total_Sales'].apply(lambda x: f"${x:,.2f}")
    summary_display['YoY_Growth_Rate'] = summary_display['YoY_Growth_Rate'].apply(lambda x: f"{x:+.2f}%")
    summary_display['Sales_Volatility'] = summary_display['Sales_Volatility'].apply(lambda x: f"{x:,.2f}")
    summary_display['AOV'] = summary_display['AOV'].apply(lambda x: f"${x:,.2f}")

    st.dataframe(summary_display, use_container_width=True)

st.markdown("<div style='height: 10px;'></div>", unsafe_allow_html=True)

# 3. Sub-Category Assignments Table wrapped in a card container with side-aligned download
with st.container(border=True):
    col_lbl, col_btn = st.columns([3, 1])
    with col_lbl:
        st.markdown(
            """
            <div style="font-size: 13px; color: #64748B; font-weight: 600; text-transform: uppercase; letter-spacing: 0.05em; padding-top: 8px;">
                Detailed Sub-Category Assignments
            </div>
            """, 
            unsafe_allow_html=True
        )
    with col_btn:
        # Download CSV
        try:
            with open(resolve_path('outputs/clustering/subcategory_clusters.csv'), 'r') as f:
                csv_data = f.read()
            st.download_button(
                label="Download Clusters CSV",
                data=csv_data,
                file_name="subcategory_clusters.csv",
                mime="text/csv",
                use_container_width=True
            )
        except Exception as e:
            st.error(f"Error loading download file: {e}")

    sub_display = sub_clusters.copy()
    sub_display['Total_Sales'] = sub_display['Total_Sales'].apply(lambda x: f"${x:,.2f}")
    sub_display['YoY_Growth_Rate'] = sub_display['YoY_Growth_Rate'].apply(lambda x: f"{x:+.2f}%")
    sub_display['Sales_Volatility'] = sub_display['Sales_Volatility'].apply(lambda x: f"{x:,.2f}")
    sub_display['AOV'] = sub_display['AOV'].apply(lambda x: f"${x:,.2f}")

    st.dataframe(sub_display, use_container_width=True)
