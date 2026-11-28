from datetime import datetime
import hashlib
import json
import os
import re
import sqlite3
import duckdb
from google import genai
from google.genai import types
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

# --- PAGE CONFIG ---
st.set_page_config(
    page_title="QueryPulse AI — Enterprise BI & Autonomous Analyst",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# --- PREMIUM SAAS CSS ---
st.markdown(
    """
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif !important;
        font-size: 15.5px !important;
        color: #1E293B;
    }
    h1, h2, h3, h4, .brand-title, .kpi-value {
        font-family: 'Plus Jakarta Sans', sans-serif !important;
        letter-spacing: -0.02em;
    }
    .stApp {
        background-color: #F3F4F8;
    }
    header[data-testid="stHeader"] {
        background: transparent !important;
    }
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #351261 0%, #1E0938 100%) !important;
        border-right: 1px solid rgba(255, 255, 255, 0.12);
    }
    section[data-testid="stSidebar"] * {
        color: #F8FAFC !important;
    }
    section[data-testid="stSidebar"] label {
        font-size: 13.5px !important;
        font-weight: 600 !important;
        color: #E9D5FF !important;
    }
    section[data-testid="stSidebar"] .stSelectbox div[data-baseweb="select"] > div,
    section[data-testid="stSidebar"] .stMultiSelect div[data-baseweb="select"] > div {
        background-color: rgba(255, 255, 255, 0.09) !important;
        border: 1px solid rgba(216, 180, 254, 0.35) !important;
        border-radius: 10px !important;
        font-size: 14px !important;
    }
    section[data-testid="stSidebar"] [data-testid="stFileUploader"] {
        background: linear-gradient(145deg, rgba(255,255,255,0.10), rgba(255,255,255,0.04));
        padding: 14px;
        border-radius: 14px;
        border: 1.5px dashed #38BDF8;
        box-shadow: inset 0 0 12px rgba(56, 189, 248, 0.12);
    }
    section[data-testid="stSidebar"] [data-testid="stFileUploader"] button {
        background: linear-gradient(135deg, #00F5D4, #38BDF8) !important;
        color: #0F172A !important;
        font-weight: 700 !important;
        border: none !important;
        border-radius: 8px !important;
        padding: 6px 14px !important;
    }
    section[data-testid="stSidebar"] .stButton > button {
        background: rgba(239, 68, 68, 0.18) !important;
        border: 1px solid rgba(248, 113, 113, 0.55) !important;
        color: #FECACA !important;
        font-weight: 700 !important;
        border-radius: 10px !important;
        padding: 10px 16px !important;
    }
    section[data-testid="stSidebar"] .stButton > button:hover {
        background: #DC2626 !important;
        color: #FFFFFF !important;
        border-color: #EF4444 !important;
    }
    .sidebar-brand-card {
        background: rgba(255, 255, 255, 0.08);
        border: 1px solid rgba(255, 255, 255, 0.16);
        border-radius: 14px;
        padding: 14px;
        margin-bottom: 14px;
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background-color: #FFFFFF;
        padding: 8px 12px;
        border-radius: 14px;
        box-shadow: 0 2px 10px rgba(15, 23, 42, 0.04);
        margin-bottom: 16px;
    }
    .stTabs [data-baseweb="tab"] {
        font-size: 14.5px !important;
        font-weight: 600 !important;
        padding: 10px 18px !important;
        border-radius: 10px !important;
        color: #475569 !important;
    }
    .stTabs [aria-selected="true"] {
        background-color: #5B2C83 !important;
        color: #FFFFFF !important;
    }
        ("admin", hash_pwd("admin123"), "Enterprise Admin", "Pro Business", 250, "Admin", ""),
    )
    cur.execute(
        "INSERT OR IGNORE INTO users (username, password, name, plan, credits, role, session_token) VALUES (?, ?, ?, ?, ?, ?, ?)",
        ("demo", hash_pwd("demo123"), "Demo Analyst", "Starter Free", 25, "Member", ""),
    cur.execute("UPDATE users SET credits = MAX(0, credits - 1) WHERE username = ?", (username,))
    conn_u.commit()
    conn_u.close()


def db_list_all_users():
    conn_u = sqlite3.connect(DB_FILE)
    df_u = pd.read_sql_query(
        "SELECT username AS Username, name AS Name, role AS Role, plan AS Plan, credits AS Credits FROM users",
        conn_u,
    )
    conn_u.close()
    df_u["Security"] = "SQLite + SHA-256"
    return df_u


init_user_db()

if "logged_in_user" not in st.session_state:
    st.session_state.logged_in_user = None

if st.session_state.logged_in_user is None:
    saved_token = st.query_params.get("auth", "")
    restored_user = db_get_user_by_token(saved_token)
    if restored_user:
        st.session_state.logged_in_user = restored_user

# --- PROFESSIONAL ENTERPRISE SPLIT-SCREEN LOGIN PORTAL ---
if st.session_state.logged_in_user is None:
    st.markdown("<br>", unsafe_allow_html=True)
    col_pad1, col_showcase, col_auth, col_pad2 = st.columns([0.4, 1.25, 1.15, 0.4])

    with col_showcase:
        showcase_html = f"""
        <div class="login-hero">
            <div style="display:flex; align-items:center; gap:14px; margin-bottom:18px;">
                {FINANCIAL_LOGO_SVG}
                <div>
                    <div style="font-size:26px; font-weight:800; line-height:1.1;">QueryPulse AI</div>
                    <div style="font-size:13px; color:#A7F3D0; font-weight:600;">ENTERPRISE FINANCIAL & BI SUITE</div>
                </div>
            </div>
            <p style="font-size:15px; color:#E2E8F0; line-height:1.6;">
                Transform raw financial ledgers, e-commerce exports, and multi-year spreadsheets into boardroom-ready intelligence using autonomous SQL and predictive AI.
            </p>
            <div class="login-feature-item">
                <b>⚡ Sub-Second DuckDB Vector Engine</b><br>
                <span style="font-size:13px; color:#CBD5E1;">Analyze hundreds of thousands of rows directly in ephemeral RAM with zero lag.</span>
            </div>
            <div class="login-feature-item">
                <b>🤖 VORTEX-3D Autonomous SQL Copilot</b><br>
                <span style="font-size:13px; color:#CBD5E1;">Ask financial questions in plain English and generate interactive Plotly charts instantly.</span>
            </div>
            <div class="login-feature-item">
                <b>🛡️ Zero-Retention Enterprise Vault</b><br>
                <span style="font-size:13px; color:#CBD5E1;">Raw spreadsheet rows never leave your session RAM; protected with SHA-256 authentication.</span>
            </div>
        </div>
        """
        st.markdown(showcase_html, unsafe_allow_html=True)

    with col_auth:
        st.markdown(
            """
            <div style="background:#FFFFFF; padding:26px 28px 14px 28px; border-radius:20px 20px 0 0; border:1px solid #E2E8F0; border-bottom:none;">
                <h3 style="margin:0; font-size:22px; color:#0F172A;">Workspace Access</h3>
                <p style="margin:4px 0 0 0; font-size:14px; color:#64748B;">Sign in to your persistent enterprise account or register below.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        auth_tab1, auth_tab2 = st.tabs(["🔐 Sign In to Workspace", "📝 Create Account"])

        with auth_tab1:
            with st.form("login_form"):
                u_name = st.text_input("Username", placeholder="Enter your username (e.g., admin)")
                u_pass = st.text_input("Password", type="password", placeholder="Enter your password")
                remember_me = st.checkbox("Keep me signed in across browser refreshes", value=True)
                submit_login = st.form_submit_button("Sign In to Enterprise Dashboard →", use_container_width=True)
                if submit_login:
                    uname_clean = u_name.strip().lower()
                    user_rec = db_get_user(uname_clean)
                    if user_rec and user_rec["password"] == hash_pwd(u_pass):
                        st.session_state.logged_in_user = uname_clean
                        if remember_me:
                            tok = hashlib.sha256(f"{uname_clean}_{user_rec['password']}".encode()).hexdigest()[:24]
                            db_update_session_token(uname_clean, tok)
                            st.query_params["auth"] = tok
                        st.rerun()
                    else:
                        st.error("Invalid credentials. Please verify your username and password.")

        with auth_tab2:
            with st.form("register_form"):
                new_fullname = st.text_input("Full Name / Company Name", placeholder="e.g., Acme Corp Analytics")
                new_user = st.text_input("Choose Username", placeholder="e.g., alex_finance")
                new_pass = st.text_input("Create Password", type="password", placeholder="Minimum 6 characters")
                submit_reg = st.form_submit_button(
                    "Create Persistent Account & Claim 25 Free Credits",
                    use_container_width=True,
                )
                if submit_reg:
                    uname_clean = new_user.strip().lower()
                    if not uname_clean or not new_pass:
                        st.warning("Both username and password are required.")
                    else:
                        created = db_create_user(uname_clean, new_pass, new_fullname or uname_clean.title())
                        if not created:
                            st.error("This username is already registered. Please use the Sign In tab.")
                        else:
                            tok = hashlib.sha256(f"{uname_clean}_{hash_pwd(new_pass)}".encode()).hexdigest()[:24]
                            db_update_session_token(uname_clean, tok)
                            st.session_state.logged_in_user = uname_clean
                            st.query_params["auth"] = tok
                            st.rerun()
    st.stop()

# --- CURRENT USER CONTEXT ---
current_username = st.session_state.logged_in_user
user_profile = db_get_user(current_username)
if user_profile is None:
    st.session_state.logged_in_user = None
    st.query_params.clear()
    st.rerun()

api_key = get_default_api_key()


@st.cache_resource
def get_duckdb():
    return duckdb.connect(database=":memory:")


def generate_sample_sales_data():
    np.random.seed(42)
    n = 1200
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    quarters = {
        "Jan": "Qtr1", "Feb": "Qtr1", "Mar": "Qtr1",
        "Apr": "Qtr2", "May": "Qtr2", "Jun": "Qtr2",
        "Jul": "Qtr3", "Aug": "Qtr3", "Sep": "Qtr3",
        "Oct": "Qtr4", "Nov": "Qtr4", "Dec": "Qtr4",
    }
    regions = [
        "Sub-Saharan Africa", "Europe", "Asia",
        "Middle East and North Africa", "Central America", "Australia", "North America",
    ]
    categories = ["Cosmetics", "Household", "Office Supplies", "Baby Food", "Cereal", "Vegetables", "Clothes", "Snacks"]
# --- SIDEBAR ---
with st.sidebar:
    sidebar_html = f"""
    <div class="sidebar-brand-card">
        <div style="display:flex; align-items:center; gap:12px; margin-bottom:10px;">
            {FINANCIAL_LOGO_SVG}
            <div>
                <div style="font-size:17px; font-weight:800; color:#FFFFFF; line-height:1.1;">QueryPulse AI</div>
                <div style="font-size:11.5px; color:#38BDF8; font-weight:600;">FINANCIAL BI WORKSPACE</div>
            </div>
        </div>
        <div style="border-top:1px solid rgba(255,255,255,0.12); padding-top:8px; margin-top:6px;">
            <div style="font-size:13.5px; font-weight:700; color:#FFFFFF;">👤 {user_profile['name']} <span style="font-size:11px; color:#D8B4FE;">(@{current_username})</span></div>
            <div style="display:flex; justify-content:space-between; background:rgba(0,0,0,0.32); padding:7px 10px; border-radius:8px; font-size:12.5px; margin-top:6px;">
                <span>💎 <b>{user_profile['plan']}</b></span>
                <span>⚡ <b>{user_profile['credits']} Credits</b></span>
            </div>
        </div>
    </div>
    """
    st.markdown(sidebar_html, unsafe_allow_html=True)

    st.markdown("### 📤 Dataset Ingestion")
    uploaded_file = st.file_uploader("Drop CSV or Excel Ledger (Max 200MB)", type=["csv", "xlsx"])
    df_raw, active_filename = load_dataframe(uploaded_file)
    st.caption(f"✅ Active: **{active_filename}** ({len(df_raw):,} rows × {len(df_raw.columns)} cols)")

    st.markdown("### 🎛️ Dynamic Auto-Slicers")
    df_filtered = df_raw.copy()

    cat_cols = df_raw.select_dtypes(include=["object", "category"]).columns.tolist()
    num_cols = df_raw.select_dtypes(include=[np.number]).columns.tolist()

    slicer_candidates = [c for c in df_raw.columns if 2 <= df_raw[c].nunique(dropna=True) <= 50][:4]
    if slicer_candidates:
        for col_s in slicer_candidates:
            opts = sorted(df_filtered[col_s].dropna().unique().tolist(), key=str)
            chosen = st.multiselect(f"Filter by {col_s}", opts, default=[])
            if chosen:
                df_filtered = df_filtered[df_filtered[col_s].isin(chosen)]
    else:
        st.caption("No categorical dimensions available for slicing.")

    st.markdown("---")
    st.caption("🛡️ Persistent Session • Zero-Retention RAM")
    if st.button("🚪 Sign Out of Workspace", use_container_width=True):
        db_update_session_token(current_username, "")
        st.session_state.logged_in_user = None
        st.query_params.clear()
        st.rerun()

conn = get_duckdb()
conn.register("filtered_df", df_filtered)
conn.execute("CREATE OR REPLACE TABLE dataset AS SELECT * FROM filtered_df")

# --- ENTERPRISE SAAS TOP HEADER ---
header_html = f"""
<div class="saas-header">
    <div class="saas-brand">
        {FINANCIAL_LOGO_SVG}
        <div>
            <div class="brand-title">QueryPulse AI</div>
            <div class="brand-sub">Enterprise Financial Intelligence & Autonomous SQL Copilot</div>
        </div>
    </div>
    <div class="saas-header-badges">
        <div class="header-pill"><span class="status-dot"></span>DuckDB Vector Engine</div>
        <div class="header-pill">📁 {active_filename} ({len(df_filtered):,} rows)</div>
        <div class="header-pill">⚡ {user_profile['credits']} AI Credits</div>
    </div>
</div>
"""
st.markdown(header_html, unsafe_allow_html=True)
    total_orders = int(df_filtered["Orders"].sum()) if "Orders" in df_filtered.columns else total_tx * 12
    total_rev = df_filtered["Revenue"].sum() if "Revenue" in df_filtered.columns else (df_filtered[num_cols[0]].sum() if num_cols else 0)
    total_cogs = df_filtered["COGS"].sum() if "COGS" in df_filtered.columns else total_rev * 0.65
    total_profit = df_filtered["Profit"].sum() if "Profit" in df_filtered.columns else total_rev - total_cogs
            month_order = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
            m_df = df_filtered.groupby("Month")[selected_metric].sum().reindex(month_order).dropna().reset_index()
            fig_m = px.bar(m_df, x="Month", y=selected_metric, title=f"Monthly {selected_metric.upper()} Performance", color_discrete_sequence=["#5B2C83"])
            fig_m.update_layout(height=280, margin=dict(l=10, r=10, t=42, b=10), plot_bgcolor="white", paper_bgcolor="white")
            st.plotly_chart(fig_m, use_container_width=True)
        elif cat_cols and num_cols:
            g_df = df_filtered.groupby(cat_cols[0])[num_cols[0]].sum().reset_index().head(12)
            fig_m = px.bar(g_df, x=cat_cols[0], y=num_cols[0], title=f"{num_cols[0]} by {cat_cols[0]}", color_discrete_sequence=["#5B2C83"])
            fig_m.update_layout(height=280, margin=dict(l=10, r=10, t=42, b=10), plot_bgcolor="white")
            st.plotly_chart(fig_m, use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown('<div class="chart-box">', unsafe_allow_html=True)
        if "Region" in df_filtered.columns and selected_metric in df_filtered.columns:
            r_df = df_filtered.groupby("Region")[selected_metric].sum().reset_index().sort_values(by=selected_metric, ascending=True)
            fig_r = px.bar(r_df, x=selected_metric, y="Region", orientation="h", title=f"Total {selected_metric.upper()} by Region", color_discrete_sequence=["#0EA5E9"])
            fig_r.update_layout(height=280, margin=dict(l=10, r=10, t=42, b=10), plot_bgcolor="white", paper_bgcolor="white")
            st.plotly_chart(fig_r, use_container_width=True)
        elif len(cat_cols) > 1 and num_cols:
            r_df = df_filtered.groupby(cat_cols[1])[num_cols[0]].sum().reset_index().head(8)
            fig_r = px.bar(r_df, x=num_cols[0], y=cat_cols[1], orientation="h", title=f"{num_cols[0]} by {cat_cols[1]}", color_discrete_sequence=["#0EA5E9"])
            fig_r.update_layout(height=280, margin=dict(l=10, r=10, t=42, b=10), plot_bgcolor="white")
            st.plotly_chart(fig_r, use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)

    with col_mid:
        loc_count = df_filtered["Region"].nunique() * 26 if "Region" in df_filtered.columns else len(df_filtered.columns) * 15
        st.markdown(
            f"""
            <div class="chart-box" style="text-align:center; border-bottom: 6px solid #5B2C83;">
                <div style="font-size:13.5px; color:#64748B; font-weight:700;">Active Segments</div>
                <div class="kpi-value" style="font-size:34px !important; color:#1E293B !important; line-height:1.15; margin:4px 0;">{loc_count}</div>
                <hr style="margin:10px 0;">
                <div style="font-size:12px; color:#64748B; font-weight:600;">Distribution Mix</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        ring_colors = ["#5B2C83", "#0EA5E9", "#F59E0B"]
        if "Shipping_Window" in df_filtered.columns:
            vc = df_filtered["Shipping_Window"].value_counts(normalize=True).head(3) * 100
            ring_specs = [(str(idx)[:16], round(val, 1), ring_colors[i]) for i, (idx, val) in enumerate(vc.items())]
        elif cat_cols:
            vc = df_filtered[cat_cols[0]].value_counts(normalize=True).head(3) * 100
            ring_specs = [(str(idx)[:16], round(val, 1), ring_colors[i]) for i, (idx, val) in enumerate(vc.items())]
        else:
            ring_specs = [("Tier 1", 47.0, "#5B2C83"), ("Tier 2", 37.3, "#0EA5E9"), ("Tier 3", 15.7, "#F59E0B")]

        for label, pct, clr in ring_specs:
            fig_d = go.Figure(data=[go.Pie(values=[pct, max(0, 100 - pct)], hole=0.72, marker_colors=[clr, "#E2E8F0"], textinfo="none")])
            fig_d.update_layout(
                height=138,
                margin=dict(l=5, r=5, t=24, b=5),
                showlegend=False,
                paper_bgcolor="white",
                title=dict(text=label, font=dict(size=12, color="#334155"), x=0.5),
                annotations=[dict(text=f"<b>{pct}%</b>", x=0.5, y=0.5, font_size=14, showarrow=False, font_color=clr)],
            )
            st.plotly_chart(fig_d, use_container_width=True)

    with col_right:
        st.markdown('<div class="chart-box">', unsafe_allow_html=True)
        if "Sales_Channel" in df_filtered.columns and selected_metric in df_filtered.columns:
            ch_df = df_filtered.groupby("Sales_Channel")[selected_metric].sum().reset_index()
            fig_ch = px.area(ch_df, x="Sales_Channel", y=selected_metric, title=f"{selected_metric.upper()} by Sales Channel", color_discrete_sequence=["#6D28D9"], markers=True)
            fig_ch.update_layout(height=280, margin=dict(l=10, r=10, t=42, b=10), plot_bgcolor="white", paper_bgcolor="white")
            st.plotly_chart(fig_ch, use_container_width=True)
        elif num_cols:
            fig_ch = px.area(df_filtered.head(50), y=num_cols[0], title=f"Sequence Trend: {num_cols[0]}", color_discrete_sequence=["#6D28D9"])
            fig_ch.update_layout(height=280, margin=dict(l=10, r=10, t=42, b=10), plot_bgcolor="white")
            st.plotly_chart(fig_ch, use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown('<div class="chart-box">', unsafe_allow_html=True)
        if "Item_Type" in df_filtered.columns and selected_metric in df_filtered.columns:
            tm_df = df_filtered.groupby("Item_Type")[selected_metric].sum().reset_index()
            fig_tm = px.treemap(tm_df, path=["Item_Type"], values=selected_metric, title=f"{selected_metric.upper()} Share by Category", color=selected_metric, color_continuous_scale=["#6366F1", "#8B5CF6", "#EC4899", "#F59E0B"])
            fig_tm.update_layout(height=280, margin=dict(l=10, r=10, t=42, b=10), paper_bgcolor="white")
            fig_tm.update_coloraxes(showscale=False)
            st.plotly_chart(fig_tm, use_container_width=True)
        elif cat_cols and num_cols:
            tm_df = df_filtered.groupby(cat_cols[0])[num_cols[0]].sum().reset_index()
            fig_tm = px.treemap(tm_df, path=[cat_cols[0]], values=num_cols[0], title=f"Share Breakdown by {cat_cols[0]}")
            fig_tm.update_layout(height=280, margin=dict(l=10, r=10, t=42, b=10))
            st.plotly_chart(fig_tm, use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)

    with st.expander("✨ AI Executive Briefing & Anomaly Scanner (2026 Autonomous BI Engine)", expanded=False):
        st.write("Generate an instant CFO-level summary of key drivers, outliers, and growth opportunities across your active dataset.")
        if st.button("⚡ Run Autonomous Executive Briefing (1 Credit)", key="exec_brief_btn"):
            if user_profile["credits"] <= 0:
                st.error("Insufficient AI credits. Please upgrade your plan under Plans & Billing.")
            elif not api_key:
                st.error("Server GEMINI_API_KEY is not configured in Secrets.")
            else:
                with st.spinner("Scanning dataset distributions and statistical anomalies..."):
                    try:
                        client = genai.Client(api_key=api_key)
                        summary_stats = df_filtered.describe(include="all").to_markdown()
                        brief_prompt = (
                            "You are an Enterprise Chief Financial Analyst. Analyze these dataset summary statistics and provide 4 concise, high-impact bullet points covering: (1) Top Revenue/Volume Driver, (2) Risk or Anomaly Detected, (3) Margin/Efficiency Observation, and (4) Strategic Next Action. Use clean executive English.\n\nStatistics:\n"
                            + summary_stats[:4000]
                        )
                        brief_resp = None
                        for m_name in ["gemini-2.5-flash", "gemini-2.0-flash", "gemini-3.8-flash"]:
                            try:
                                brief_resp = client.models.generate_content(model=m_name, contents=brief_prompt)
                                break
                            except Exception:
                                continue
                        if brief_resp:
                            db_deduct_credit(current_username)
                            st.markdown(brief_resp.text)
                        else:
                            st.warning("AI inference nodes are temporarily busy. Please retry in a few seconds.")
                    except Exception as ex:
                        st.error(f"Briefing Error: {ex}")

# ==========================================
# TAB 2: 3D ROBOT AI CHATBOT
# ==========================================
with tab_robot:
    robot_html = f"""
    <div class="robot-stage">
        <div class="bot-3d">
            <div class="bot-antenna"></div>
            <div class="bot-head">
                <div class="bot-visor">
                    <div class="bot-eye"></div>
                    <div class="bot-eye"></div>
                </div>
                <div class="bot-mouth"></div>
            </div>
        </div>
        <div>
            <h3 style="margin:0; color:#00F5D4; font-size:21px;">VORTEX-3D Autonomous Data Copilot</h3>
            <p style="margin:6px 0 0 0; font-size:15px; color:#E2E8F0; line-height:1.5;">
                Connected to live DuckDB memory table with <b>{len(df_filtered):,} active records</b>. Ask any analytical question or request custom executive visualizations.
            </p>
        </div>
    </div>
    """
    st.markdown(robot_html, unsafe_allow_html=True)

    qp1, qp2, qp3 = st.columns(3)
    suggested_q = None
    with qp1:
        if st.button("📊 Top 5 Categories by Performance", use_container_width=True):
            suggested_q = f"Show the top 5 {cat_cols[0] if cat_cols else 'categories'} ranked by {num_cols[0] if num_cols else 'count'} with a bar chart."
    with qp2:
        if st.button("📈 Trend & Growth Breakdown", use_container_width=True):
            suggested_q = f"Analyze the distribution of {num_cols[0] if num_cols else 'records'} across {cat_cols[-1] if cat_cols else 'all segments'} and plot a chart."
    with qp3:
        if st.button("🔍 High-Value Outliers & Summary", use_container_width=True):
            suggested_q = "Identify the top 10 highest value records in the dataset and summarize key patterns."

    if "bot_messages" not in st.session_state:
        st.session_state.bot_messages = [{
            "role": "assistant",
            "content": "Welcome! I am **VORTEX-3D**, your autonomous SQL & Business Intelligence copilot. Your dataset is indexed in DuckDB. Ask me to rank top segments, compute profit margins, detect anomalies, or generate custom Plotly charts.",
        }]

    for idx, msg in enumerate(st.session_state.bot_messages):
        with st.chat_message(msg["role"], avatar="🤖" if msg["role"] == "assistant" else "👤"):
            st.markdown(msg["content"])
            if msg.get("sql"):
                with st.expander("🔎 View Generated DuckDB SQL Query"):
                    st.code(msg["sql"], language="sql")
            if msg.get("fig") is not None:
                st.plotly_chart(msg["fig"], use_container_width=True, key=f"bot_chart_{idx}")
                    for m_name in ["gemini-2.5-flash", "gemini-2.0-flash", "gemini-3.8-flash"]:
                        exec(parsed["chart_code"], {"__builtins__": {}}, safe_ns)
                        fig_out = safe_ns.get("fig")
                        if fig_out:
                            st.plotly_chart(fig_out, use_container_width=True)
                    st.dataframe(res_df, use_container_width=True)

                    st.session_state.bot_messages.append({
                        "role": "assistant",
                        "content": parsed["insight"],
                        "sql": parsed["sql_query"],
                        "fig": fig_out,
                        "df": res_df,
                    })
                except Exception as e:
                    st.error(f"Analysis Error: {e}")

# ==========================================
# TAB 3: DATA EXPLORER & EXPORT
# ==========================================
with tab_data:
    st.markdown("### 📋 Live Dataset Explorer & Filtered Export")
    st.write(f"Displaying **{len(df_filtered):,}** filtered records across **{len(df_filtered.columns)}** columns from `{active_filename}`.")
    st.dataframe(df_filtered, use_container_width=True, height=400)

    csv_export = df_filtered.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="⬇️ Export Filtered Dataset (CSV)",
        data=csv_export,
        file_name=f"QueryPulse_Export_{datetime.now().strftime('%Y%m%d')}.csv",
        mime="text/csv",
    )

# ==========================================
# TAB 4: SUBSCRIPTION & PAYMENT BILLING
# ==========================================
with tab_billing:
    st.markdown("### 💳 Enterprise Subscription Plans & AI Credits")
    st.info(f"Active Workspace: **{user_profile['name']}** (@{current_username}) | Current Tier: **{user_profile['plan']}** | Available Credits: **{user_profile['credits']}**")
        if st.button("Activate Pro Business (₹1,299)", key="buy_1299", use_container_width=True):
            db_update_plan_credits(current_username, "Pro Business", 500)
            st.success("🚀 Pro Business Plan Activated! +500 AI Credits credited.")
            st.rerun()

    with p3:
        st.markdown(
            """
            <div class="price-card">
                <h4>Enterprise Suite</h4>
                <h2 style="color:#5B2C83;">₹2,999 <span style="font-size:14px; color:#64748B;">/ month</span></h2>
                <p>✅ <b>2,000 AI Analyst Queries</b></p>
                <p>✅ Dedicated API & White-Label BI</p>
                <p>✅ Zero-Retention Vault Compliance</p>
                <p>✅ 24/7 Priority Dedicated Support</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button("Activate Enterprise (₹2,999)", key="buy_2999", use_container_width=True):
footer_html = f"""
st.markdown(footer_html, unsafe_allow_html=True)

...

[Message clipped]  View entire message
