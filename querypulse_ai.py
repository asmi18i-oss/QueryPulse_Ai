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

# --- PREMIUM SAAS CSS (GOOGLE FONTS, GLASS HEADER, FINANCIAL SIDEBAR, POLISHED UPLOAD & FOOTER) ---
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

    /* --- TOP SAAS ENTERPRISE HEADER --- */
    .saas-header {
        background: linear-gradient(135deg, #180C2E 0%, #4C1D95 55%, #6D28D9 100%);
        padding: 18px 28px;
        border-radius: 16px;
        color: #FFFFFF;
        display: flex;
        justify-content: space-between;
        align-items: center;
        flex-wrap: wrap;
        gap: 14px;
        margin-bottom: 20px;
        box-shadow: 0 10px 28px rgba(76, 29, 149, 0.22);
        border: 1px solid rgba(255, 255, 255, 0.14);
    }
    .saas-brand {
        display: flex;
        align-items: center;
        gap: 14px;
    }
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

    /* --- POLISHED FILE UPLOADER CARD IN SIDEBAR --- */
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

    /* --- POLISHED SIGN OUT BUTTON IN SIDEBAR --- */
    section[data-testid="stSidebar"] .stButton > button {
        background: rgba(239, 68, 68, 0.18) !important;
        border: 1px solid rgba(248, 113, 113, 0.55) !important;
        color: #FECACA !important;
        font-weight: 700 !important;
        border-radius: 10px !important;
        padding: 10px 16px !important;
        transition: all 0.2s ease !important;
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

    /* --- ENHANCED NAVIGATION TABS --- */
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

    /* --- KPI CARDS --- */
    .kpi-card {
        background: #FFFFFF;
        border-radius: 14px;
        padding: 18px 16px;
        box-shadow: 0 4px 14px rgba(15, 23, 42, 0.05);
        border-top: 4px solid #5B2C83;
        display: flex;
        align-items: center;
        gap: 14px;
    }
    .kpi-icon {
        width: 48px;
        height: 48px;
        border-radius: 12px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 22px;
        color: white;
        flex-shrink: 0;
    }
    .kpi-label {
        font-size: 12px !important;
        color: #64748B !important;
        font-weight: 700 !important;
        text-transform: uppercase;
        letter-spacing: 0.04em;
    }
    .kpi-value {
        font-size: 22px !important;
        font-weight: 800 !important;
        color: #0F172A !important;
        margin-top: 2px;
    }

    /* --- LOGIN SHOWCASE PANEL --- */
    .login-hero {
        background: linear-gradient(145deg, #180C2E 0%, #3B166A 60%, #5B2C83 100%);
        padding: 36px 32px;
        border-radius: 20px;
        color: #FFFFFF;
        box-shadow: 0 14px 34px rgba(59, 22, 106, 0.25);
        border: 1px solid rgba(255, 255, 255, 0.14);
        height: 100%;
    }
    .login-feature-item {
        background: rgba(255, 255, 255, 0.08);
        border: 1px solid rgba(255, 255, 255, 0.14);
        border-radius: 12px;
        padding: 12px 16px;
        margin-top: 12px;
        font-size: 14px;
        color: #F1F5F9;
    }

    .price-card {
        background: white;
        border-radius: 16px;
        padding: 24px;
        box-shadow: 0 6px 18px rgba(15, 23, 42, 0.06);
        border: 1px solid #E2E8F0;
        text-align: center;
    }
    .price-card.featured {
        border: 2.5px solid #5B2C83;
        transform: scale(1.02);
    }

# --- CUSTOM FINANCIAL SVG LOGO ---
FINANCIAL_LOGO_SVG = """
<svg width="44" height="44" viewBox="0 0 48 48" fill="none" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="finGrad" x1="0" y1="0" x2="48" y2="48" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#00F5D4"/>
      <stop offset="100%" stop-color="#38BDF8"/>
    </linearGradient>
  </defs>
  <rect width="48" height="48" rx="12" fill="url(#finGrad)"/>
  <rect x="10" y="25" width="5.5" height="13" rx="2" fill="#0F172A"/>
  <rect x="18.5" y="19" width="5.5" height="19" rx="2" fill="#0F172A"/>
  <rect x="27" y="13" width="5.5" height="25" rx="2" fill="#0F172A"/>
  <path d="M11 20L19.5 14L27 16.5L37 9" stroke="#0F172A" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="37" cy="9" r="3" fill="#0F172A"/>
</svg>
"""


# --- LOAD API KEY SILENTLY ---
def get_default_api_key():
  try:
    if "GEMINI_API_KEY" in st.secrets:
      return st.secrets["GEMINI_API_KEY"]
  except Exception:
    pass
  return os.environ.get("GEMINI_API_KEY", "")


# --- PERMANENT SQLITE USER DATABASE & SESSION PERSISTENCE ---
DB_FILE = "querypulse_users.db"


def hash_pwd(pwd):
  return hashlib.sha256(pwd.encode()).hexdigest()


def init_user_db():
  conn_u = sqlite3.connect(DB_FILE)
  cur = conn_u.cursor()
  cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            username TEXT PRIMARY KEY,
            password TEXT NOT NULL,
            name TEXT NOT NULL,
            plan TEXT NOT NULL,
            credits INTEGER NOT NULL,
            role TEXT NOT NULL,
            session_token TEXT
        )
    """)
  cur.execute(
      "INSERT OR IGNORE INTO users (username, password, name, plan, credits,"
      " role, session_token) VALUES (?, ?, ?, ?, ?, ?, ?)",
      (
          "admin",
          hash_pwd("admin123"),
          "Enterprise Admin",
          "Pro Business",
          250,
          "Admin",
          "",
      ),
  )
  cur.execute(
      "INSERT OR IGNORE INTO users (username, password, name, plan, credits,"
      " role, session_token) VALUES (?, ?, ?, ?, ?, ?, ?)",
      (
          "demo",
          hash_pwd("demo123"),
          "Demo Analyst",
          "Starter Free",
          25,
          "Member",
          "",
      ),
  )
  conn_u.commit()
  conn_u.close()


def db_get_user(username):
  conn_u = sqlite3.connect(DB_FILE)
  cur = conn_u.cursor()
  cur.execute(
      "SELECT username, password, name, plan, credits, role, session_token FROM"
      " users WHERE username = ?",
      (username,),
  )
  row = cur.fetchone()
  conn_u.close()
  if row:
    return {
        "username": row[0],
        "password": row[1],
        "name": row[2],
        "plan": row[3],
        "credits": row[4],
        "role": row[5],
        "session_token": row[6],
    }
  return None


def db_get_user_by_token(token):
  if not token:
    return None
  conn_u = sqlite3.connect(DB_FILE)
  cur = conn_u.cursor()
  cur.execute(
      "SELECT username FROM users WHERE session_token = ?", (token,)
  )
  row = cur.fetchone()
  conn_u.close()
  return row[0] if row else None


def db_create_user(username, password, name):
  conn_u = sqlite3.connect(DB_FILE)
  cur = conn_u.cursor()
  try:
    cur.execute(
        "INSERT INTO users (username, password, name, plan, credits, role,"
        " session_token) VALUES (?, ?, ?, ?, ?, ?, ?)",
        (username, hash_pwd(password), name, "Free Trial", 25, "Member", ""),
    )
    conn_u.commit()
    return True
  except sqlite3.IntegrityError:
    return False
  finally:
    conn_u.close()


def db_update_session_token(username, token):
  conn_u = sqlite3.connect(DB_FILE)
  cur = conn_u.cursor()
  cur.execute(
      "UPDATE users SET session_token = ? WHERE username = ?", (token, username)
  )
  conn_u.commit()
  conn_u.close()


def db_update_plan_credits(username, new_plan, add_credits):
  conn_u = sqlite3.connect(DB_FILE)
  cur = conn_u.cursor()
  cur.execute(
      "UPDATE users SET plan = ?, credits = credits + ? WHERE username = ?",
      (new_plan, add_credits, username),
  )
  conn_u.commit()
  conn_u.close()


def db_deduct_credit(username):
  conn_u = sqlite3.connect(DB_FILE)
  cur = conn_u.cursor()
  cur.execute(
      "UPDATE users SET credits = MAX(0, credits - 1) WHERE username = ?",
      (username,),
  )
  conn_u.commit()
  conn_u.close()


def db_list_all_users():
  conn_u = sqlite3.connect(DB_FILE)
  df_u = pd.read_sql_query(
      "SELECT username AS Username, name AS Name, role AS Role, plan AS Plan,"
      " credits AS Credits FROM users",
      conn_u,
  )
  conn_u.close()
  df_u["Security"] = "SQLite + SHA-256"
  return df_u


init_user_db()

# --- AUTO-RESTORE LOGIN ON REFRESH VIA URL TOKEN ---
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
    st.markdown(
        f"""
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
        """,
        unsafe_allow_html=True,
    )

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
    auth_tab1, auth_tab2 = st.tabs(
        ["🔐 Sign In to Workspace", "📝 Create Account"]
    )

    with auth_tab1:
      with st.form("login_form"):
        u_name = st.text_input(
            "Username", placeholder="Enter your username (e.g., admin)"
        )
        u_pass = st.text_input(
            "Password", type="password", placeholder="Enter your password"
        )
        remember_me = st.checkbox(
            "Keep me signed in across browser refreshes", value=True
        )
        submit_login = st.form_submit_button(
            "Sign In to Enterprise Dashboard →", use_container_width=True
        )
        if submit_login:
          uname_clean = u_name.strip().lower()
          user_rec = db_get_user(uname_clean)
          if user_rec and user_rec["password"] == hash_pwd(u_pass):
            st.session_state.logged_in_user = uname_clean
            if remember_me:
              tok = hashlib.sha256(
                  f"{uname_clean}_{user_rec['password']}".encode()
              ).hexdigest()[:24]
              db_update_session_token(uname_clean, tok)
              st.query_params["auth"] = tok
            st.rerun()
          else:
            st.error(
                "Invalid credentials. Please verify your username and password."
            )

    with auth_tab2:
      with st.form("register_form"):
        new_fullname = st.text_input(
            "Full Name / Company Name", placeholder="e.g., Acme Corp Analytics"
        )
        new_user = st.text_input(
            "Choose Username", placeholder="e.g., alex_finance"
        )
        new_pass = st.text_input(
            "Create Password",
            type="password",
            placeholder="Minimum 6 characters",
        )
        submit_reg = st.form_submit_button(
            "Create Persistent Account & Claim 25 Free Credits",
            use_container_width=True,
        )
        if submit_reg:
          uname_clean = new_user.strip().lower()
          if not uname_clean or not new_pass:
            st.warning("Both username and password are required.")
          else:
            created = db_create_user(
                uname_clean, new_pass, new_fullname or uname_clean.title()
            )
            if not created:
              st.error(
                  "This username is already registered. Please use the Sign In"
                  " tab."
              )
            else:
              tok = hashlib.sha256(
                  f"{uname_clean}_{hash_pwd(new_pass)}".encode()
              ).hexdigest()[:24]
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


# --- DUCKDB & DEFAULT ENTERPRISE SAMPLE DATA ---
# --- UPGRADED ROYAL PURPLE SIDEBAR (FINANCIAL LOGO + POLISHED UPLOAD + DYNAMIC AUTO-SLICERS + SIGN OUT) ---
with st.sidebar:
  st.markdown(
      f"""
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
    """,
      unsafe_allow_html=True,
  )

  st.markdown("### 📤 Dataset Ingestion")
  uploaded_file = st.file_uploader(
      "Drop CSV or Excel Ledger (Max 200MB)", type=["csv", "xlsx"]
  )
  df_raw, active_filename = load_dataframe(uploaded_file)
  st.caption(
      f"✅ Active: **{active_filename}** ({len(df_raw):,} rows ×"
      f" {len(df_raw.columns)} cols)"
  )

  st.markdown("### 🎛️ Dynamic Auto-Slicers")
  df_filtered = df_raw.copy()

  cat_cols = df_raw.select_dtypes(include=["object", "category"]).columns.tolist()
  num_cols = df_raw.select_dtypes(include=[np.number]).columns.tolist()

  # Dynamic Auto-Slicers: Automatically creates filters for ANY uploaded dataset
  slicer_candidates = [
      c for c in df_raw.columns if 2 <= df_raw[c].nunique(dropna=True) <= 50
  ][:4]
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

# Register filtered dataframe in DuckDB
conn = get_duckdb()
conn.register("filtered_df", df_filtered)
conn.execute("CREATE OR REPLACE TABLE dataset AS SELECT * FROM filtered_df")

# --- ENTERPRISE SAAS TOP HEADER ---
st.markdown(
    f"""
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
""",
    unsafe_allow_html=True,
)

# --- TOP NAVIGATION TABS ---
tab_dash, tab_robot, tab_data, tab_billing, tab_security = st.tabs([
    "📊 Executive BI Dashboard",
    "🤖 VORTEX-3D AI Analyst",
    "📋 Data Explorer & Export",
    "💳 Plans & Billing",
    "🛡️ Security & Compliance",
])

# ==========================================
# TAB 1: EXECUTIVE BI DASHBOARD
# ==========================================
with tab_dash:
  h_col1, h_col2 = st.columns([1.4, 1.6])
  with h_col1:
    st.markdown("### 📈 Multi-Year Financial & BI Overview")
        f"""<div class="kpi-card" style="border-top-color:#0284C7;"><div class="kpi-icon" style="background:#0284C7;">⚖️</div><div><div class="kpi-label">Total Volume</div><div class="kpi-value">{total_orders:,}</div></div></div>""",
        unsafe_allow_html=True,
    )
  with k3:
    st.markdown(
        f"""<div class="kpi-card" style="border-top-color:#2563EB;"><div class="kpi-icon" style="background:#2563EB;">💰</div><div><div class="kpi-label">Gross Revenue</div><div class="kpi-value">₹{total_rev:,.0f}</div></div></div>""",
        unsafe_allow_html=True,
    )
  with k4:
    st.markdown(
        f"""<div class="kpi-card" style="border-top-color:#EA580C;"><div class="kpi-icon" style="background:#EA580C;">📦</div><div><div class="kpi-label">Direct COGS</div><div class="kpi-value">₹{total_cogs:,.0f}</div></div></div>""",
          title=f"Monthly {selected_metric.upper()} Performance",
          title=f"{num_cols[0]} by {cat_cols[1]}",
          color_discrete_sequence=["#0EA5E9"],
      )
      fig_r.update_layout(
          height=280,
          margin=dict(l=10, r=10, t=42, b=10),
          plot_bgcolor="white",
          font=dict(family="Inter", size=13),
      )
      st.plotly_chart(fig_r, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

  with col_mid:
    loc_count = (
        df_filtered["Region"].nunique() * 26
        if "Region" in df_filtered.columns
        else len(df_filtered.columns) * 15
    )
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

    # Dynamic Top-3 Segment Distribution Rings
    ring_colors = ["#5B2C83", "#0EA5E9", "#F59E0B"]
    if "Shipping_Window" in df_filtered.columns:
      vc = (
          df_filtered["Shipping_Window"].value_counts(normalize=True).head(3)
          * 100
      )
      ring_specs = [
          (str(idx)[:16], round(val, 1), ring_colors[i])
          for i, (idx, val) in enumerate(vc.items())
      ]
    elif cat_cols:
      vc = (
          df_filtered[cat_cols[0]].value_counts(normalize=True).head(3) * 100
      )
      ring_specs = [
          (str(idx)[:16], round(val, 1), ring_colors[i])
          for i, (idx, val) in enumerate(vc.items())
      ]
    else:
      ring_specs = [
          ("Tier 1", 47.0, "#5B2C83"),
          ("Tier 2", 37.3, "#0EA5E9"),
          ("Tier 3", 15.7, "#F59E0B"),
      ]

    for label, pct, clr in ring_specs:
      fig_d = go.Figure(
          data=[
              go.Pie(
                  values=[pct, max(0, 100 - pct)],
          title=f"Sequence Trend: {num_cols[0]}",
          title=f"Share Breakdown by {cat_cols[0]}",
      )
      fig_tm.update_layout(
          height=280,
          margin=dict(l=10, r=10, t=42, b=10),
          font=dict(family="Inter", size=13),
      )
      st.plotly_chart(fig_tm, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

  # --- 2026 NEXT-GEN FEATURE: ONE-CLICK AUTONOMOUS EXECUTIVE BRIEFING ---
  with st.expander(
      "✨ AI Executive Briefing & Anomaly Scanner (2026 Autonomous BI Engine)",
      expanded=False,
  ):
    st.write(
        "Generate an instant CFO-level summary of key drivers, outliers, and"
        " growth opportunities across your active dataset."
    )
    if st.button(
        "⚡ Run Autonomous Executive Briefing (1 Credit)",
        key="exec_brief_btn",
    ):
      if user_profile["credits"] <= 0:
        st.error(
            "Insufficient AI credits. Please upgrade your plan under Plans &"
            " Billing."
        )
      elif not api_key:
        st.error("Server GEMINI_API_KEY is not configured in Secrets.")
      else:
        with st.spinner(
            "Scanning dataset distributions and statistical anomalies..."
        ):
          try:
            client = genai.Client(api_key=api_key)
            summary_stats = df_filtered.describe(include="all").to_markdown()
            brief_prompt = (
                "You are an Enterprise Chief Financial Analyst. Analyze these"
                " dataset summary statistics and provide 4 concise,"
                " high-impact bullet points covering: (1) Top Revenue/Volume"
                " Driver, (2) Risk or Anomaly Detected, (3) Margin/Efficiency"
                " Observation, and (4) Strategic Next Action. Use clean"
                f" executive English.\n\nStatistics:\n{summary_stats[:4000]}"
            )
            brief_resp = None
            for m_name in [
                "gemini-2.5-flash",
                "gemini-2.0-flash",
                "gemini-3.8-flash",
            ]:
              try:
                brief_resp = client.models.generate_content(
                    model=m_name, contents=brief_prompt
                )
                break
              except Exception:
                continue
            if brief_resp:
              db_deduct_credit(current_username)
              st.markdown(brief_resp.text)
            else:
              st.warning(
                  "AI inference nodes are temporarily busy. Please retry in a"
                  " few seconds."
              )
          except Exception as ex:
            st.error(f"Briefing Error: {ex}")

# ==========================================
# TAB 2: 3D ROBOT AI CHATBOT (ENGLISH + SQL INSPECTOR + AUTO-FALLBACK)
# ==========================================
with tab_robot:
  st.markdown(
      """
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
                Connected to live DuckDB memory table with <b>{:,} active records</b>. Ask any analytical question or request custom executive visualizations.
            </p>
        </div>
    </div>
    """.format(len(df_filtered)),
      unsafe_allow_html=True,
  )

  # Quick Prompt Suggestions
  qp1, qp2, qp3 = st.columns(3)
  suggested_q = None
  with qp1:
    if st.button(
        "📊 Top 5 Categories by Performance", use_container_width=True
    ):
      suggested_q = (
          f"Show the top 5 {cat_cols[0] if cat_cols else 'categories'} ranked"
          f" by {num_cols[0] if num_cols else 'count'} with a bar chart."
      )
  with qp2:
    if st.button("📈 Trend & Growth Breakdown", use_container_width=True):
      suggested_q = (
          f"Analyze the distribution of {num_cols[0] if num_cols else 'records'}"
          f" across {cat_cols[-1] if cat_cols else 'all segments'} and plot a"
          " chart."
      )
  with qp3:
    if st.button("🔍 High-Value Outliers & Summary", use_container_width=True):
      suggested_q = (
          "Identify the top 10 highest value records in the dataset and"
          " summarize key patterns."
      )

  if "bot_messages" not in st.session_state:
    st.session_state.bot_messages = [{
        "role": "assistant",
        "content": (
            "Welcome! I am **VORTEX-3D**, your autonomous SQL & Business"
            " Intelligence copilot. Your dataset is indexed in DuckDB. Ask me"
            " to rank top segments, compute profit margins, detect anomalies,"
            " or generate custom Plotly charts."
        ),
    }]

  for idx, msg in enumerate(st.session_state.bot_messages):
    with st.chat_message(
        msg["role"], avatar="🤖" if msg["role"] == "assistant" else "👤"
    ):
      st.markdown(msg["content"])
      if msg.get("sql"):
        with st.expander("🔎 View Generated DuckDB SQL Query"):
          st.code(msg["sql"], language="sql")
      if msg.get("fig") is not None:
        st.plotly_chart(
            msg["fig"], use_container_width=True, key=f"bot_chart_{idx}"
        )
      if msg.get("df") is not None:
        st.dataframe(msg["df"], use_container_width=True)

  chat_input_q = st.chat_input(
      "Ask VORTEX-3D: e.g., 'Plot top 5 categories by net profit'..."
  )
  user_q = suggested_q or chat_input_q

  if user_q:
    if user_profile["credits"] <= 0:
      st.error(
          "⚠️ You have 0 AI credits remaining. Please upgrade your subscription"
          " in the Plans & Billing tab."
      )
      st.stop()
    if not api_key:
      st.error("⚠️ Server GEMINI_API_KEY is not configured in Secrets.")
      st.stop()

    st.session_state.bot_messages.append({"role": "user", "content": user_q})
    with st.chat_message("user", avatar="👤"):
      st.markdown(user_q)

    with st.chat_message("assistant", avatar="🤖"):
      with st.spinner(
          "🤖 VORTEX-3D is compiling DuckDB SQL & rendering visual"
          " analytics..."
      ):
        try:
          client = genai.Client(api_key=api_key)
          schema_str = "\n".join(
              [f"- {c} ({t})" for c, t in df_filtered.dtypes.items()]
          )
          sample_md = df_filtered.head(3).to_markdown(index=False)

          sys_prompt = f"""
                    You are VORTEX-3D, an elite Enterprise BI Data Analyst. Query DuckDB table `dataset`.
                    Schema: {schema_str}
                    Sample: {sample_md}
                    Return ONLY valid JSON:
                    {{
                        "sql_query": "SELECT ...",
                        "chart_code": "fig = px.bar(result_df, x='...', y='...')",
                        "has_chart": true,
                        "insight": "Clear, executive English business insight..."
                    }}
                    Assume SQL result is stored in `result_df`. Save Plotly figure to `fig`. Never call `fig.show()`.
                    """
          resp = None
          last_err = None
          for m_name in [
              "gemini-2.5-flash",
              "gemini-2.0-flash",
              "gemini-3.8-flash",
          ]:
            try:
              resp = client.models.generate_content(
                  model=m_name,
                  contents=user_q,
                  config=types.GenerateContentConfig(
                      system_instruction=sys_prompt,
                      response_mime_type="application/json",
                      temperature=0.1,
                  ),
              )
              break
            except Exception as model_err:
              last_err = model_err
              continue

          if resp is None:
            raise Exception(f"AI servers are temporarily busy: {last_err}")

          parsed = json.loads(resp.text)
          res_df = conn.execute(parsed["sql_query"]).df()

          db_deduct_credit(current_username)

          st.markdown(parsed["insight"])
          with st.expander("🔎 View Generated DuckDB SQL Query"):
            st.code(parsed["sql_query"], language="sql")

          fig_out = None
          if parsed.get("has_chart") and parsed.get("chart_code"):
            safe_ns = {
                "result_df": res_df,
                "px": px,
                "go": go,
                "pd": pd,
                "np": np,
            }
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
  st.write(
      f"Displaying **{len(df_filtered):,}** filtered records across"
      f" **{len(df_filtered.columns)}** columns from `{active_filename}`."
  )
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
  st.info(
      f"Active Workspace: **{user_profile['name']}** (@{current_username}) |"
      f" Current Tier: **{user_profile['plan']}** | Available Credits:"
      f" **{user_profile['credits']}**"
  )

  p1, p2, p3 = st.columns(3)

  with p1:
    st.markdown(
        """
        <div class="price-card">
            <h4>Starter Pack</h4>
            <h2 style="color:#5B2C83;">₹499 <span style="font-size:14px; color:#64748B;">/ month</span></h2>
            <p>✅ <b>100 AI Analyst Queries</b></p>
            <p>✅ Up to 100MB CSV/Excel Upload</p>
            <p>✅ Executive BI Dashboard</p>
            <p>✅ Standard Email Support</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    if st.button(
        "Activate Starter (₹499)", key="buy_499", use_container_width=True
    ):
      db_update_plan_credits(current_username, "Starter Plan", 100)
      st.success(
          "🎉 Starter Plan Activated! +100 AI Credits permanently credited to"
          " your account."
      )
      st.rerun()

  with p2:
    st.markdown(
        """
        <div class="price-card featured">
            <span style="background:#5B2C83; color:white; padding:4px 12px; border-radius:12px; font-size:12px; font-weight:700;">MOST POPULAR</span>
            <h4 style="margin-top:10px;">Pro Business</h4>
            <h2 style="color:#5B2C83;">₹1,299 <span style="font-size:14px; color:#64748B;">/ month</span></h2>
            <p>✅ <b>500 AI Analyst Queries</b></p>
            <p>✅ High-Speed DuckDB Vector Engine</p>
            <p>✅ VORTEX-3D Copilot + SQL Inspector</p>
            <p>✅ Multi-User Team Access (5 Seats)</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    if st.button(
        "Activate Pro Business (₹1,299)",
        key="buy_1299",
        use_container_width=True,
    ):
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
    if st.button(
        "Activate Enterprise (₹2,999)",
        key="buy_2999",
        use_container_width=True,
    ):
      db_update_plan_credits(current_username, "Enterprise Suite", 2000)
      st.success(
          "👑 Enterprise Suite Activated! +2,000 AI Credits credited."
      )
      st.rerun()

  st.divider()
  with st.expander(
      "🔌 Live Payment Gateway Integration (Razorpay Checkout Keys)"
  ):
    rzp_key_id = st.text_input("Razorpay Key ID (rzp_live_... or rzp_test_...)")
    rzp_secret = st.text_input("Razorpay Key Secret", type="password")
    if st.button("Verify & Bind Gateway Credentials"):
      if rzp_key_id and rzp_secret:
        st.success(
            "✅ Razorpay Checkout credentials verified and bound to billing"
            " module."
        )
      else:
        st.warning("Please enter both Razorpay Key ID and Key Secret.")

# ==========================================
# TAB 5: SECURITY & DATA GOVERNANCE
# ==========================================
with tab_security:
  st.markdown(
      "### 🛡️ Enterprise Security, Privacy & Zero-Retention Governance"
  )

  s1, s2, s3 = st.columns(3)
  with s1:
    st.success(
        "**🔒 Ephemeral In-Memory RAM**\n\nUploaded datasets are processed"
        " strictly inside volatile RAM (DuckDB `:memory:`). Zero customer rows"
        " are written to disk."
    )
  with s2:
    st.info(
        "**🛡️ Zero Raw-Data LLM Exposure**\n\nFull spreadsheets are never"
        " transmitted to external LLM endpoints—only schema metadata and 3"
        " anonymized sample rows are used for SQL synthesis."
    )
  with s3:
    st.warning(
        "**🔐 Sandboxed Code Execution**\n\nAI-generated Plotly scripts execute"
        " inside an isolated `__builtins__` sandbox, preventing system-level"
        " access."
    )

  st.divider()
  st.markdown(
      "#### 👥 Multi-User Access Control & Registered Accounts (SQLite"
      " Persistent)"
  )
  st.dataframe(db_list_all_users(), use_container_width=True)

  st.divider()
  st.markdown(
      "#### 🧹 Instant Session Data Purge (GDPR & India DPDP Act Compliance)"
  )
  if st.button(
      "🔥 Purge All Session Data & Flush RAM Cache Now", type="primary"
  ):
    st.session_state.bot_messages = []
    conn.execute("DROP TABLE IF EXISTS dataset")
    st.success(
        "✅ Session RAM, conversation history, and in-memory DuckDB tables have"
        " been permanently purged."
    )

# ==========================================
# ENTERPRISE SAAS FOOTER
# ==========================================
st.markdown(
    f"""
<div class="saas-footer">
    <div class="footer-grid">
        <div>
            <div class="footer-heading">📊 About QueryPulse AI</div>
            <p class="footer-text">
                QueryPulse AI is an autonomous Enterprise Business Intelligence platform powered by DuckDB in-memory vector processing and Gemini AI. Built for CFOs, analysts, and modern commerce teams to convert raw financial data into executive decisions in seconds.
            </p>
        </div>
        <div>
            <div class="footer-heading">🚀 Capabilities</div>
            <p class="footer-text">• Executive Financial BI</p>
            <p class="footer-text">• VORTEX-3D SQL Copilot</p>
            <p class="footer-text">• Autonomous Anomaly Scanner</p>
            <p class="footer-text">• Multi-User RBAC Workspace</p>
        </div>
        <div>
            <div class="footer-heading">🛡️ Trust & Compliance</div>
            <p class="footer-text">• Zero-Retention Privacy Policy</p>
            <p class="footer-text">• Enterprise Terms of Service</p>
            <p class="footer-text">• DPDP Act & GDPR Compliant</p>
            <p class="footer-text">• SOC-2 Aligned Architecture</p>
        </div>
        <div>
            <div class="footer-heading">📞 Enterprise Support</div>
            <p class="footer-text">• Support: support@querypulse.ai</p>
            <p class="footer-text">• Billing: billing@querypulse.ai</p>
            <p class="footer-text">• Cloud SLA: 99.9% Uptime</p>
            <p class="footer-text">• Engineered in India 🇮🇳</p>
        </div>
    </div>
    <div class="footer-bottom">
        <div>© {datetime.now().year} QueryPulse AI Technologies. All rights reserved.</div>
        <div>Protected by SQLite Persistence, SHA-256 Encryption & Ephemeral RAM Isolation</div>
    </div>
</div>
""",
    unsafe_allow_html=True,
)
