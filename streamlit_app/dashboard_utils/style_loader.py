import streamlit as st
import sys
import os

def apply_custom_style():
    """Injects core UI design styles once per session to avoid re-injecting on every rerun."""
    # Guard: only inject CSS once per browser session to prevent rerun flicker
    if st.session_state.get("_css_injected"):
        return
    st.session_state["_css_injected"] = True

    # Inject Google Fonts as a non-blocking <link> preload — NOT as @import inside <style>
    st.markdown(
        '<link rel="preconnect" href="https://fonts.googleapis.com">'
        '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
        '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">',
        unsafe_allow_html=True
    )

    st.markdown("""
        <style>
        /* Base Page Styles */
        .stApp {
            background-color: #FFFFFF;
            font-family: 'Inter', system-ui, -apple-system, sans-serif;
        }

        /* Sidebar Styling */
        [data-testid="stSidebar"] {
            background-color: #F8FAFC !important;
            border-right: 1px solid #E2E8F0 !important;
            padding-top: 10px !important;
        }

        /* Hide Default Sidebar Nav */
        [data-testid="stSidebarNav"] {
            display: none !important;
        }

        /* Custom Container Cards (via st.container(border=True)) */
        div[data-testid="stVerticalBlockBorderWrapper"] {
            background-color: #FFFFFF !important;
            border: 1px solid #E2E8F0 !important;
            border-radius: 12px !important;
            padding: 20px !important;
            box-shadow: 0 1px 3px 0 rgba(0, 0, 0, 0.05) !important;
            margin-bottom: 16px !important;
        }

        /* Custom buttons styling */
        .stButton>button {
            border-radius: 8px !important;
            padding: 8px 16px !important;
            font-weight: 500 !important;
            font-family: 'Inter', sans-serif !important;
            transition: all 0.2s ease-in-out !important;
        }
        
        /* Metric blocks default override */
        div[data-testid="stMetric"] {
            background-color: #F8FAFC !important;
            border: 1px solid #E2E8F0 !important;
            padding: 16px !important;
            border-radius: 10px !important;
        }
        
        /* Equal height columns styling */
        [data-testid="column"] {
            display: flex;
            flex-direction: column;
            min-width: 0 !important;
        }
        [data-testid="column"] > div {
            flex-grow: 1;
            display: flex;
            flex-direction: column;
            min-width: 0 !important;
        }
        [data-testid="column"] > div > div {
            flex-grow: 1;
            min-width: 0 !important;
        }
        
        /* Expander headers */
        .streamlit-expanderHeader {
            font-weight: 600 !important;
            color: #0F172A !important;
            background-color: #F8FAFC !important;
            border: 1px solid #E2E8F0 !important;
            border-radius: 8px !important;
        }

        /* KPI Card styles & Hover Effect */
        .kpi-card {
            box-sizing: border-box !important;
            word-wrap: break-word !important;
            word-break: break-word !important;
            width: 100% !important;
            min-width: 0 !important;
        }
        .kpi-card * {
            box-sizing: border-box !important;
        }
        .kpi-card:hover {
            border-color: #CBD5E1 !important;
            box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05), 0 2px 4px -2px rgba(0, 0, 0, 0.05) !important;
            transform: translateY(-2px);
        }

        /* Compact Multiselect adjustments */
        span[data-baseweb="tag"] {
            background-color: #F1F5F9 !important;
            border: 1px solid #E2E8F0 !important;
            color: #475569 !important;
            border-radius: 4px !important;
            padding-top: 0px !important;
            padding-bottom: 0px !important;
            margin-top: 1px !important;
            margin-bottom: 1px !important;
            height: 18px !important;
            font-size: 11px !important;
        }
        span[data-baseweb="tag"] span {
            font-size: 11px !important;
        }
        div[data-baseweb="select"] > div {
            min-height: 28px !important;
            height: auto !important;
            padding-top: 1px !important;
            padding-bottom: 1px !important;
            border-radius: 6px !important;
            background-color: #FFFFFF !important;
        }
        div.stMultiSelect {
            margin-bottom: 0px !important;
        }

        /* Hide default loading grey skeletons */
        [data-testid="stSkeleton"], .stSkeleton {
            display: none !important;
        }
        </style>
    """, unsafe_allow_html=True)

def draw_sidebar(active_page):
    """Draws a clean, styled custom sidebar navigation replacing the default multi-page list."""
    apply_custom_style()
    with st.sidebar:
        # Title branding (Sales Intelligence Platform logo style)
        st.markdown(
            """
            <div style="padding: 10px 0px 20px 0px;">
                <div style="font-size: 18px; font-weight: 700; color: #0F172A; display: flex; align-items: center; gap: 8px;">
                    Sales Intelligence Platform
                </div>
                <div style="font-size: 11px; color: #64748B; margin-top: 4px; font-weight: bold; text-transform: uppercase; letter-spacing: 0.05em;">
                    Enterprise Analytics Platform
                </div>
            </div>
            <hr style="margin-top: 0px; margin-bottom: 20px; border-top: 1px solid #E2E8F0;"/>
            """,
            unsafe_allow_html=True
        )
        
        # Navigation Items (no emojis)
        nav_items = [
            {"name": "Home",             "path": "pages/home.py"},
            {"name": "Sales Overview",   "path": "pages/1_Sales_Overview.py"},
            {"name": "Forecast Explorer","path": "pages/2_Forecast_Explorer.py"},
            {"name": "Anomaly Report",   "path": "pages/3_Anomaly_Report.py"},
            {"name": "Demand Segments",  "path": "pages/4_Product_Demand_Segments.py"}
        ]
        
        for item in nav_items:
            is_active = (item["name"] == active_page)
            btn_label = item["name"]
            if st.button(
                btn_label,
                key=f"nav_btn_{item['name'].lower().replace(' ', '_')}",
                use_container_width=True,
                type="primary" if is_active else "secondary"
            ):
                st.switch_page(item["path"])

        st.markdown(
            """
            <div style="position: fixed; bottom: 20px; font-size: 11px; color: #94A3B8;">
                Mohammad Zuheer — Data Science Intern
            </div>
            """,
            unsafe_allow_html=True
        )

def render_kpi_card(title, value, subtext=None, tooltip=None):
    """Renders a polished, equal-height metric card container using raw HTML/CSS with hover animations and tooltips (no emojis)."""
    subtext_html = f"<div style='font-size: 12px; color: #64748B; margin-top: 8px; font-weight: 400;'>{subtext}</div>" if subtext else ""
    icon_html = f'<span title="{tooltip}" style="cursor: help; font-size: 14px; color: #64748B; opacity: 0.6; font-weight: 500;">ⓘ</span>' if tooltip else ''
    
    html_content = (
        f'<div class="kpi-card" style="background-color: #FFFFFF; border: 1px solid #E2E8F0; '
        f'padding: 20px; border-radius: 12px; box-shadow: 0 1px 3px 0 rgba(0,0,0,0.05); '
        f'display: flex; flex-direction: column; justify-content: space-between; '
        f'transition: all 0.2s ease-in-out; height: 100%;">'
        f'<div>'
        f'<div style="display: flex; justify-content: space-between; align-items: start; margin-bottom: 8px;">'
        f'<span style="font-size: 11px; color: #64748B; font-weight: 600; text-transform: uppercase; letter-spacing: 0.05em;">{title}</span>'
        f'{icon_html}'
        f'</div>'
        f'<div style="font-size: clamp(18px, 1.8vw, 24px); color: #2b5c8f; font-weight: 700; line-height: 1.2; letter-spacing: -0.02em;">{value}</div>'
        f'</div>'
        f'{subtext_html}'
        f'</div>'
    )
    st.markdown(html_content, unsafe_allow_html=True)

def format_plotly_figure(fig):
    """Formats Plotly figure styles to match the premium transparent-layout design language."""
    fig.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(family="Inter, system-ui, -apple-system, sans-serif", color="#64748B", size=11),
        title=dict(font=dict(color="#0F172A", size=14, weight="bold"), x=0.01, y=0.98),
        margin=dict(t=50, b=40, l=40, r=20),
        xaxis=dict(
            gridcolor="#F1F5F9", 
            linecolor="#E2E8F0",
            tickfont=dict(color="#64748B")
        ),
        yaxis=dict(
            gridcolor="#F1F5F9", 
            linecolor="#E2E8F0",
            tickfont=dict(color="#64748B")
        ),
        legend=dict(
            font=dict(color="#475569"),
            bgcolor="rgba(255,255,255,0.8)",
            bordercolor="#E2E8F0",
            borderwidth=1
        )
    )
    return fig
