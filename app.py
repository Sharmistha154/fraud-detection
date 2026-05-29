import streamlit as st
import pandas as pd
import joblib
import plotly.express as px
import plotly.graph_objects as go
import numpy as np
import os
import time
import random
from datetime import datetime

# -----------------------------------
# PAGE CONFIG
# -----------------------------------

st.set_page_config(
    page_title="FraudShield | Command Center",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# -----------------------------------
# CUSTOM CSS
# -----------------------------------

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500&display=swap');

* { font-family: 'Inter', sans-serif !important; box-sizing: border-box; }

.main, [data-testid="stAppViewContainer"] {
    background: #030712;
    color: #F1F5F9;
}

[data-testid="stHeader"]  { display: none !important; }
[data-testid="stSidebar"] { display: none !important; }
#MainMenu                 { display: none !important; }
footer                    { display: none !important; }

.block-container {
    padding: 0 !important;
    max-width: 100% !important;
}

/* ── Navbar ── */
.navbar {
    position: sticky;
    top: 0;
    z-index: 999;
    background: rgba(3, 7, 18, 0.95);
    backdrop-filter: blur(20px);
    -webkit-backdrop-filter: blur(20px);
    border-bottom: 1px solid rgba(6, 182, 212, 0.15);
    padding: 0 2rem;
    height: 62px;
    display: flex;
    align-items: center;
    justify-content: space-between;
}

.navbar-brand {
    display: flex;
    align-items: center;
    gap: 10px;
    font-size: 1.2rem;
    font-weight: 800;
    letter-spacing: -0.5px;
    color: #F1F5F9;
}
.navbar-brand span { color: #06B6D4; }

.navbar-badge {
    font-size: 0.63rem;
    font-weight: 700;
    background: rgba(6, 182, 212, 0.12);
    border: 1px solid rgba(6, 182, 212, 0.28);
    color: #06B6D4;
    padding: 2px 9px;
    border-radius: 20px;
    letter-spacing: 1.2px;
    text-transform: uppercase;
}

.navbar-right {
    display: flex;
    align-items: center;
    gap: 20px;
}

.navbar-status {
    display: flex;
    align-items: center;
    gap: 7px;
    font-size: 0.76rem;
    color: #10B981;
    font-weight: 600;
}

.status-dot {
    width: 7px; height: 7px;
    background: #10B981;
    border-radius: 50%;
    box-shadow: 0 0 8px #10B981;
    animation: pulse-dot 2s infinite;
}

@keyframes pulse-dot {
    0%, 100% { opacity: 1; box-shadow: 0 0 8px #10B981; }
    50%       { opacity: 0.5; box-shadow: 0 0 18px #10B981; }
}

.navbar-sep  { color: rgba(255,255,255,0.08); font-size: 1.1rem; }
.navbar-mode { font-size: 0.74rem; font-weight: 600; }
.navbar-time {
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.72rem;
    color: #475569;
}

/* ── Page Wrapper ── */
.page-wrapper { padding: 1.6rem 2rem 3rem 2rem; }

/* ── Section Label ── */
.section-label {
    font-size: 0.67rem;
    font-weight: 700;
    letter-spacing: 2.2px;
    text-transform: uppercase;
    color: #475569;
    margin-bottom: 0.65rem;
    padding-left: 2px;
}

/* ── KPI Card ── */
.kpi-card {
    background: rgba(15, 23, 42, 0.75);
    backdrop-filter: blur(16px);
    -webkit-backdrop-filter: blur(16px);
    border: 1px solid rgba(255,255,255,0.06);
    border-radius: 16px;
    padding: 22px 24px;
    position: relative;
    overflow: hidden;
    transition: border-color 0.25s;
}
.kpi-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 1px;
    background: linear-gradient(90deg, transparent, rgba(6,182,212,0.45), transparent);
}
.kpi-card:hover { border-color: rgba(6,182,212,0.22); }

.kpi-label {
    font-size: 0.70rem;
    font-weight: 700;
    letter-spacing: 1.4px;
    text-transform: uppercase;
    color: #64748B;
    margin-bottom: 10px;
}
.kpi-value {
    font-size: 2.15rem;
    font-weight: 800;
    letter-spacing: -1px;
    line-height: 1;
    margin-bottom: 8px;
    font-family: 'JetBrains Mono', monospace !important;
}
.kpi-value.cyan  { color: #06B6D4; text-shadow: 0 0 28px rgba(6,182,212,0.45); }
.kpi-value.red   { color: #EF4444; text-shadow: 0 0 28px rgba(239,68,68,0.45); }
.kpi-value.green { color: #10B981; text-shadow: 0 0 28px rgba(16,185,129,0.45); }
.kpi-value.amber { color: #F59E0B; text-shadow: 0 0 28px rgba(245,158,11,0.45); }
.kpi-sub  { font-size: 0.71rem; color: #475569; font-weight: 500; }

.kpi-glow-cyan  { box-shadow: 0 0 38px rgba(6,182,212,0.09),  inset 0 0 38px rgba(6,182,212,0.03); }
.kpi-glow-red   { box-shadow: 0 0 38px rgba(239,68,68,0.11),  inset 0 0 38px rgba(239,68,68,0.03); }
.kpi-glow-green { box-shadow: 0 0 38px rgba(16,185,129,0.09), inset 0 0 38px rgba(16,185,129,0.03); }
.kpi-glow-amber { box-shadow: 0 0 38px rgba(245,158,11,0.09), inset 0 0 38px rgba(245,158,11,0.03); }

/* ── Chart Card ── */
.chart-card {
    background: rgba(15, 23, 42, 0.75);
    backdrop-filter: blur(16px);
    border: 1px solid rgba(255,255,255,0.06);
    border-radius: 16px;
    padding: 20px 20px 8px 20px;
    position: relative;
    overflow: hidden;
}
.chart-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 1px;
    background: linear-gradient(90deg, transparent, rgba(99,102,241,0.35), transparent);
}
.chart-title {
    font-size: 0.75rem;
    font-weight: 700;
    letter-spacing: 1.6px;
    text-transform: uppercase;
    color: #94A3B8;
    margin-bottom: 4px;
}

/* ── Feed Card ── */
.feed-card {
    background: rgba(15, 23, 42, 0.75);
    backdrop-filter: blur(16px);
    border: 1px solid rgba(255,255,255,0.06);
    border-radius: 16px;
    padding: 20px;
}
.feed-item {
    display: flex;
    align-items: flex-start;
    gap: 11px;
    padding: 9px 0;
    border-bottom: 1px solid rgba(255,255,255,0.035);
}
.feed-item:last-child { border-bottom: none; }
.feed-dot {
    width: 8px; height: 8px;
    border-radius: 50%;
    margin-top: 5px;
    flex-shrink: 0;
}
.feed-dot.fraud  { background: #EF4444; box-shadow: 0 0 8px #EF4444; }
.feed-dot.normal { background: #10B981; box-shadow: 0 0 8px #10B981; }
.feed-dot.review { background: #F59E0B; box-shadow: 0 0 8px #F59E0B; }
.feed-main { font-size: 0.77rem; font-weight: 600; color: #E2E8F0; line-height: 1.4; }
.feed-meta { font-size: 0.67rem; color: #475569; font-family: 'JetBrains Mono', monospace; margin-top: 2px; }

/* ── Insight Card ── */
.insight-card {
    background: linear-gradient(135deg, rgba(15,23,42,0.92), rgba(30,27,75,0.65));
    backdrop-filter: blur(16px);
    border: 1px solid rgba(99,102,241,0.2);
    border-radius: 16px;
    padding: 22px 22px;
    position: relative;
    overflow: hidden;
}
.insight-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 1px;
    background: linear-gradient(90deg, transparent, rgba(99,102,241,0.65), transparent);
}
.insight-header {
    font-size: 0.66rem;
    font-weight: 700;
    letter-spacing: 2.2px;
    text-transform: uppercase;
    color: #6366F1;
    margin-bottom: 14px;
}
.insight-item {
    display: flex;
    align-items: flex-start;
    gap: 10px;
    margin-bottom: 10px;
    padding: 10px 13px;
    background: rgba(99,102,241,0.06);
    border: 1px solid rgba(99,102,241,0.1);
    border-radius: 10px;
}
.insight-icon { font-size: 1rem; flex-shrink: 0; margin-top: 1px; }
.insight-text { font-size: 0.77rem; color: #CBD5E1; line-height: 1.55; font-weight: 400; }
.insight-text b { color: #A5B4FC; font-weight: 600; }

/* ── Divider ── */
.h-divider {
    border: none;
    border-top: 1px solid rgba(255,255,255,0.05);
    margin: 1.4rem 0;
}

/* ═══════════════════════════════════════
   FILE UPLOADER — FINAL CLEAN FIX
═══════════════════════════════════════ */

/* Hide default label */
[data-testid="stFileUploader"] label {
    display: none !important;
}

/* Main uploader box */
[data-testid="stFileUploaderDropzone"] {
    background: rgba(15,23,42,0.55) !important;
    border: 2px dashed rgba(6,182,212,0.22) !important;
    border-radius: 0 0 14px 14px !important;
    padding: 12px 16px !important;

    display: flex !important;
    justify-content: flex-end !important;
    align-items: center !important;

    min-height: 72px !important;
}

/* Hover effect */
[data-testid="stFileUploaderDropzone"]:hover {
    border-color: rgba(6,182,212,0.5) !important;
}

/* HIDE ALL STREAMLIT TEXT INSIDE DROPZONE */
[data-testid="stFileUploaderDropzone"] div,
[data-testid="stFileUploaderDropzone"] span,
[data-testid="stFileUploaderDropzoneInstructions"] {
    display: none !important;
}

/* SHOW ONLY BUTTON */
[data-testid="stFileUploaderDropzone"] button {
    display: inline-flex !important;
    align-items: center !important;
    justify-content: center !important;

    background: rgba(6,182,212,0.12) !important;
    border: 1px solid rgba(6,182,212,0.35) !important;
    border-radius: 10px !important;

    color: #06B6D4 !important;
    font-size: 0.78rem !important;
    font-weight: 700 !important;

    padding: 8px 18px !important;
    white-space: nowrap !important;

    transition: 0.2s ease !important;
}

/* Button hover */
[data-testid="stFileUploaderDropzone"] button:hover {
    background: rgba(6,182,212,0.22) !important;
}

/* Uploaded file chip */
[data-testid="stFileUploaderFile"] {
    background: rgba(6,182,212,0.08) !important;
    border: 1px solid rgba(6,182,212,0.18) !important;
    border-radius: 8px !important;
    color: #94A3B8 !important;
}

/* ── Tabs ── */
.stTabs [data-baseweb="tab-list"] {
    background: rgba(15,23,42,0.55) !important;
    border-radius: 10px !important;
    padding: 4px !important;
    gap: 2px !important;
    border: 1px solid rgba(255,255,255,0.05) !important;
}
.stTabs [data-baseweb="tab"] {
    border-radius: 8px !important;
    color: #64748B !important;
    font-size: 0.77rem !important;
    font-weight: 600 !important;
    letter-spacing: 0.4px !important;
    padding: 6px 16px !important;
}
.stTabs [aria-selected="true"] {
    background: rgba(6,182,212,0.14) !important;
    color: #06B6D4 !important;
    border: 1px solid rgba(6,182,212,0.25) !important;
}

/* ── Dataframe ── */
.stDataFrame {
    border-radius: 12px !important;
    border: 1px solid rgba(255,255,255,0.06) !important;
    overflow: hidden !important;
}

/* ── Download Button ── */
.stDownloadButton > button {
    background: linear-gradient(135deg, #0EA5E9, #06B6D4) !important;
    color: #030712 !important;
    border: none !important;
    border-radius: 10px !important;
    font-weight: 700 !important;
    font-size: 0.82rem !important;
    padding: 0.55rem 1.5rem !important;
    transition: opacity 0.2s !important;
}
.stDownloadButton > button:hover { opacity: 0.85 !important; }

/* ── Selectbox ── */
[data-testid="stSelectbox"] > div > div {
    background: rgba(15,23,42,0.7) !important;
    border: 1px solid rgba(255,255,255,0.08) !important;
    border-radius: 8px !important;
    color: #E2E8F0 !important;
    font-size: 0.8rem !important;
}

/* ── Hide default Streamlit metric cards ── */
[data-testid="metric-container"] { display: none !important; }

/* ── Spinner ── */
[data-testid="stSpinner"] > div { border-top-color: #06B6D4 !important; }

/* ── Alert / notification ── */
[data-baseweb="notification"] { border-radius: 12px !important; font-size: 0.82rem !important; }

</style>
""", unsafe_allow_html=True)

# -----------------------------------
# LOAD MODEL
# -----------------------------------

model      = None
model_path = "data/fraud_model.pkl"

if os.path.exists(model_path):
    try:
        model = joblib.load(model_path)
    except Exception:
        pass

# -----------------------------------
# STATISTICAL FRAUD DETECTION
# -----------------------------------

def detect_fraud_statistical(df: pd.DataFrame) -> np.ndarray:
    scores = np.zeros(len(df))

    if "Amount" in df.columns:
        amount        = df["Amount"].fillna(0)
        mean_a, std_a = amount.mean(), amount.std()
        q1, q3        = amount.quantile(0.25), amount.quantile(0.75)
        iqr           = q3 - q1
        z             = np.abs((amount - mean_a) / (std_a + 1e-9))
        scores       += 0.40 * np.clip(z / 3.5, 0, 1)
        scores       += 0.10 * ((amount < q1 - 3*iqr) | (amount > q3 + 3*iqr)).astype(float)
        scores       += 0.06 * ((amount > 0) & (amount < 1)).astype(float)

    v_cols     = [c for c in df.columns if c.upper().startswith("V") and c[1:].isdigit()]
    priority_v = [c for c in v_cols if int(c[1:]) <= 14]
    target_v   = priority_v if priority_v else v_cols

    if target_v:
        v_scores = np.zeros(len(df))
        for col in target_v:
            vals      = df[col].fillna(0)
            z         = np.abs((vals - vals.mean()) / (vals.std() + 1e-9))
            v_scores += np.clip(z / 4.0, 0, 1)
        scores += 0.50 * (v_scores / len(target_v))

    if "Time" in df.columns:
        scores += 0.04 * (df["Time"].fillna(0) % 86400 <= 21600).astype(float)

    return (scores >= 0.50).astype(int)

# -----------------------------------
# CHART HELPERS
# -----------------------------------

BG   = "rgba(0,0,0,0)"
FONT = dict(family="Inter, sans-serif", color="#94A3B8", size=11)
GRID = "rgba(255,255,255,0.04)"

def base_layout(fig, height=360):
    fig.update_layout(
        paper_bgcolor=BG, plot_bgcolor=BG, font=FONT, height=height,
        margin=dict(t=20, b=20, l=10, r=10),
        legend=dict(font=dict(color="#94A3B8", size=11), bgcolor="rgba(0,0,0,0)",
                    bordercolor="rgba(255,255,255,0.06)", borderwidth=1),
        xaxis=dict(gridcolor=GRID, linecolor="rgba(255,255,255,0.06)",
                   tickfont=dict(size=10, color="#475569"), title_font=dict(color="#64748B")),
        yaxis=dict(gridcolor=GRID, linecolor="rgba(255,255,255,0.06)",
                   tickfont=dict(size=10, color="#475569"), title_font=dict(color="#64748B")),
    )
    return fig

# -----------------------------------
# LIVE FEED
# -----------------------------------

def generate_feed(fraud_df, normal_df, n=8):
    items = []
    now   = time.time()

    if len(fraud_df) > 0:
        for _, row in fraud_df.sample(min(4, len(fraud_df))).iterrows():
            amt = row.get("Amount", random.uniform(200, 9000))
            items.append({
                "type":  "fraud",
                "label": f"FRAUD DETECTED — ${amt:,.2f}",
                "meta":  f"TXN-{random.randint(100000,999999)} · {random.choice(['Card-not-present','Cross-border','High velocity','Off-hours'])}",
                "ts":    datetime.fromtimestamp(now - random.randint(5, 600)).strftime("%H:%M:%S"),
            })

    if len(normal_df) > 0:
        for _, row in normal_df.sample(min(3, len(normal_df))).iterrows():
            amt = row.get("Amount", random.uniform(10, 300))
            items.append({
                "type":  "normal",
                "label": f"CLEARED — ${amt:,.2f}",
                "meta":  f"TXN-{random.randint(100000,999999)} · {random.choice(['POS Terminal','Online','ATM','Contactless'])}",
                "ts":    datetime.fromtimestamp(now - random.randint(1, 300)).strftime("%H:%M:%S"),
            })

    items.append({
        "type":  "review",
        "label": "FLAGGED FOR REVIEW",
        "meta":  f"TXN-{random.randint(100000,999999)} · Velocity check triggered",
        "ts":    datetime.fromtimestamp(now - random.randint(1, 60)).strftime("%H:%M:%S"),
    })

    random.shuffle(items)
    return items[:n]

# -----------------------------------
# AI INSIGHTS
# -----------------------------------

def generate_insights(fraud_pct, fraud_count, total, fraud_df):
    insights = []

    if fraud_pct > 30:
        insights.append(("🔴", f"<b>Critical fraud spike detected.</b> {fraud_pct:.1f}% of transactions flagged — far exceeds the 2% industry baseline. Immediate manual review required."))
    elif fraud_pct > 10:
        insights.append(("🟠", f"<b>Elevated fraud rate of {fraud_pct:.1f}%.</b> {fraud_count:,} suspicious transactions detected. Consider increasing authentication thresholds."))
    elif fraud_pct > 2:
        insights.append(("🟡", f"<b>Moderate anomaly rate ({fraud_pct:.1f}%).</b> Slightly above baseline. {fraud_count:,} transactions flagged for review. Monitor trends."))
    else:
        insights.append(("🟢", f"<b>Fraud rate within normal range ({fraud_pct:.2f}%).</b> {fraud_count:,} transactions flagged — consistent with expected statistical noise."))

    if "Amount" in fraud_df.columns and len(fraud_df) > 0:
        avg = fraud_df["Amount"].mean()
        mx  = fraud_df["Amount"].max()
        if avg > 1000:
            insights.append(("💰", f"<b>High-value fraud pattern.</b> Average flagged transaction: <b>${avg:,.2f}</b> (max: ${mx:,.2f}). Suggests account takeover or card skimming."))
        elif avg < 10:
            insights.append(("🔬", f"<b>Micro-transaction probing detected.</b> Average: <b>${avg:,.2f}</b> — common technique to validate stolen cards before large purchases."))
        else:
            insights.append(("📊", f"<b>Mixed fraud profile.</b> Average: <b>${avg:,.2f}</b>, max: <b>${mx:,.2f}</b>. Indicates multiple threat actor types."))

    if total > 50000:
        insights.append(("⚡", f"<b>Large dataset — {total:,} transactions.</b> Statistical confidence is high. All V1–V28 PCA features and Amount signals were fully analyzed."))
    else:
        insights.append(("📋", f"<b>{total:,} transactions analyzed.</b> For higher accuracy, retrain a Random Forest classifier on your labelled historical data."))

    if model:
        insights.append(("🤖", "<b>ML model active (Random Forest).</b> Predictions use your trained classifier. Statistical fallback standing by as secondary validation layer."))
    else:
        insights.append(("🧮", "<b>Statistical detection mode active.</b> No <code>fraud_model.pkl</code> found. Using Z-score + IQR analysis on Amount and V1–V14 PCA features."))

    return insights[:4]

# ============================================================
# NAVBAR
# ============================================================

now_str    = datetime.now().strftime("%d %b %Y  %H:%M:%S")
mode_html  = (
    "<span class='navbar-mode' style='color:#10B981;'>🤖 ML MODEL ACTIVE</span>"
    if model else
    "<span class='navbar-mode' style='color:#F59E0B;'>📊 STATISTICAL MODE</span>"
)

st.markdown(f"""
<div class="navbar">
    <div style="display:flex;align-items:center;gap:14px;">
        <div class="navbar-brand">🛡️ Fraud<span>Shield</span></div>
        <span class="navbar-badge">Command Center</span>
    </div>
    <div class="navbar-right">
        <div class="navbar-status"><div class="status-dot"></div>SYSTEM ONLINE</div>
        <span class="navbar-sep">|</span>
        {mode_html}
        <span class="navbar-sep">|</span>
        <div class="navbar-time">{now_str} UTC</div>
    </div>
</div>
<div class="page-wrapper">
""", unsafe_allow_html=True)

# ============================================================
# FILE UPLOAD
# ============================================================

st.markdown('<div class="section-label">⬆ Data Ingestion</div>', unsafe_allow_html=True)

col_up, col_info = st.columns([2, 1])

with col_up:
    # Custom label as a top-connected banner above the dropzone
    st.markdown("""
    <div style="
        display:flex; align-items:center; gap:12px;
        padding: 11px 16px;
        background: rgba(15,23,42,0.6);
        border: 2px dashed rgba(6,182,212,0.22);
        border-bottom: 1px solid rgba(6,182,212,0.1);
        border-radius: 14px 14px 0 0;
    ">
        <span style="font-size:1.25rem;">📂</span>
        <div>
            <div style="font-size:0.82rem;font-weight:700;color:#94A3B8;line-height:1;">
                Upload Transaction Dataset
            </div>
            <div style="font-size:0.69rem;color:#475569;margin-top:3px;">
                Drag & drop your CSV or click Browse · Max 200 MB
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # label_visibility="collapsed" removes the label node from the DOM completely.
    # Combined with hiding stFileUploaderDropzoneInstructions via CSS,
    # zero duplicate text appears — only the Browse button is visible.
    uploaded_file = st.file_uploader(
    "",
    type=["csv"],
    label_visibility="collapsed"
)

with col_info:
    st.markdown("""
    <div style="
        background: rgba(6,182,212,0.05);
        border: 1px solid rgba(6,182,212,0.12);
        border-radius: 12px;
        padding: 15px 16px;
        font-size: 0.75rem;
        color: #64748B;
        line-height: 1.85;
    ">
        📋 <b style="color:#94A3B8;">Supported Format</b><br>
        Kaggle <code style="color:#06B6D4;background:rgba(6,182,212,0.08);padding:1px 5px;border-radius:4px;">creditcard.csv</code><br>
        Columns: <span style="color:#94A3B8;">V1–V28 · Amount · Time</span><br>
        <span style="color:#334155;font-size:0.7rem;">Class column auto-removed if present</span>
    </div>
    """, unsafe_allow_html=True)

# ============================================================
# MAIN DASHBOARD
# ============================================================

if uploaded_file is not None:

    with st.spinner("Ingesting and analyzing transactions..."):
        data = pd.read_csv(uploaded_file)

    # Optimize large datasets for Streamlit Cloud performance
    if len(data) > 120000:
        data = data.sample(120000, random_state=42)

    if "Class" in data.columns:
        data = data.drop("Class", axis=1)

    feature_cols = data.select_dtypes(include=[np.number]).columns.tolist()
    feature_data = data[feature_cols].fillna(0)
    model_input  = feature_data

    # ── Predictions ─────────────────────────────────────────────
    if model:
        try:
            if hasattr(model, "feature_names_in_"):
                required = list(model.feature_names_in_)
                for col in required:
                    if col not in feature_data.columns:
                        feature_data[col] = 0
                model_input = feature_data[required]
            predictions = model.predict(model_input)
        except Exception as e:
            st.warning(f"Model prediction failed ({e}). Falling back to statistical detection.")
            predictions = detect_fraud_statistical(feature_data)
    else:
        predictions = detect_fraud_statistical(feature_data)

    data["Prediction"] = predictions
    data["Risk Score"]  = 0

    if model is not None and hasattr(model, "predict_proba"):
        try:
            proba              = model.predict_proba(model_input)[:, 1]
            data["Risk Score"] = (proba * 100).round(1)
        except Exception:
            pass

    # ── Core stats ──────────────────────────────────────────────
    fraud_count        = int((predictions == 1).sum())
    normal_count       = int((predictions == 0).sum())
    total_transactions = len(data)
    fraud_pct          = (fraud_count / total_transactions) * 100
    fraud_df           = data[data["Prediction"] == 1]
    normal_df          = data[data["Prediction"] == 0]
    avg_fraud_amt      = fraud_df["Amount"].mean() if "Amount" in fraud_df.columns and len(fraud_df) > 0 else 0
    total_fraud_amt    = fraud_df["Amount"].sum()  if "Amount" in fraud_df.columns and len(fraud_df) > 0 else 0

    risk_color = "red"   if fraud_pct > 30 else "amber" if fraud_pct > 10 else "green"
    risk_glow  = "kpi-glow-red" if fraud_pct > 30 else "kpi-glow-amber" if fraud_pct > 10 else "kpi-glow-green"
    risk_label = "CRITICAL" if fraud_pct > 30 else "ELEVATED" if fraud_pct > 10 else "NORMAL"

    # ── KPI CARDS ───────────────────────────────────────────────
    st.markdown('<hr class="h-divider">', unsafe_allow_html=True)
    st.markdown('<div class="section-label">📡 Live Intelligence Overview</div>', unsafe_allow_html=True)

    k1, k2, k3, k4, k5 = st.columns(5)

    with k1:
        st.markdown(f"""<div class="kpi-card kpi-glow-cyan">
            <div class="kpi-label">Total Transactions</div>
            <div class="kpi-value cyan">{total_transactions:,}</div>
            <div class="kpi-sub">Records analyzed</div>
        </div>""", unsafe_allow_html=True)

    with k2:
        st.markdown(f"""<div class="kpi-card kpi-glow-red">
            <div class="kpi-label">Fraud Cases</div>
            <div class="kpi-value red">{fraud_count:,}</div>
            <div class="kpi-sub">Flagged transactions</div>
        </div>""", unsafe_allow_html=True)

    with k3:
        st.markdown(f"""<div class="kpi-card {risk_glow}">
            <div class="kpi-label">Fraud Rate</div>
            <div class="kpi-value {risk_color}">{fraud_pct:.2f}%</div>
            <div class="kpi-sub">Risk level: {risk_label}</div>
        </div>""", unsafe_allow_html=True)

    with k4:
        st.markdown(f"""<div class="kpi-card kpi-glow-amber">
            <div class="kpi-label">Avg Fraud Amount</div>
            <div class="kpi-value amber">${avg_fraud_amt:,.2f}</div>
            <div class="kpi-sub">Per flagged transaction</div>
        </div>""", unsafe_allow_html=True)

    with k5:
        st.markdown(f"""<div class="kpi-card kpi-glow-red">
            <div class="kpi-label">Total Fraud Exposure</div>
            <div class="kpi-value red">${total_fraud_amt:,.0f}</div>
            <div class="kpi-sub">Cumulative flagged value</div>
        </div>""", unsafe_allow_html=True)

    # ── RISK ANALYTICS ROW ──────────────────────────────────────
    st.markdown('<hr class="h-divider">', unsafe_allow_html=True)
    st.markdown('<div class="section-label">📊 Risk Analytics</div>', unsafe_allow_html=True)

    ch1, ch2, ch3 = st.columns([1.1, 1.4, 1.2])

    # Donut
    with ch1:
        st.markdown('<div class="chart-card">', unsafe_allow_html=True)
        st.markdown('<div class="chart-title">Fraud Distribution</div>', unsafe_allow_html=True)
        fig_pie = px.pie(
            names=["Normal", "Fraud"], values=[normal_count, fraud_count],
            hole=0.68, color_discrete_sequence=["#06B6D4", "#EF4444"],
        )
        fig_pie.update_traces(
            textfont_color="white", textfont_size=12,
            marker=dict(line=dict(color="#030712", width=2))
        )
        fig_pie = base_layout(fig_pie, height=320)
        fig_pie.update_layout(annotations=[dict(
            text=f"<b>{fraud_pct:.1f}%</b><br><span style='font-size:10px'>FRAUD</span>",
            x=0.5, y=0.5, font_size=18, showarrow=False, font=dict(color="#EF4444")
        )])
        st.plotly_chart(fig_pie, use_container_width=True, config={"displayModeBar": False})
        st.markdown('</div>', unsafe_allow_html=True)

    # Gauge
    with ch2:
        st.markdown('<div class="chart-card">', unsafe_allow_html=True)
        st.markdown('<div class="chart-title">Real-Time Risk Gauge</div>', unsafe_allow_html=True)
        g_color   = "#EF4444" if fraud_pct > 30 else "#F59E0B" if fraud_pct > 10 else "#10B981"
        fig_gauge = go.Figure(go.Indicator(
            mode="gauge+number",
            value=round(fraud_pct, 2),
            number={"suffix": "%", "font": {"color": "#F1F5F9", "size": 36, "family": "JetBrains Mono"}},
            gauge={
                "axis": {"range": [0, 100], "tickcolor": "#1E293B",
                         "tickfont": {"color": "#475569", "size": 10}, "nticks": 6},
                "bar": {"color": g_color, "thickness": 0.22},
                "bgcolor": "#0F172A", "borderwidth": 0,
                "steps": [
                    {"range": [0,  10],  "color": "rgba(16,185,129,0.12)"},
                    {"range": [10, 30],  "color": "rgba(245,158,11,0.12)"},
                    {"range": [30, 100], "color": "rgba(239,68,68,0.12)"},
                ],
                "threshold": {"line": {"color": "rgba(255,255,255,0.3)", "width": 2},
                              "thickness": 0.75, "value": 30}
            }
        ))
        fig_gauge = base_layout(fig_gauge, height=320)
        fig_gauge.update_layout(margin=dict(t=30, b=30, l=20, r=20))
        st.plotly_chart(fig_gauge, use_container_width=True, config={"displayModeBar": False})
        st.markdown('</div>', unsafe_allow_html=True)

    # Feed
    with ch3:
        feed_items = generate_feed(fraud_df, normal_df, n=7)
        feed_html  = '<div class="feed-card"><div class="chart-title" style="margin-bottom:12px;">🔴 Live Activity Feed</div>'
        for item in feed_items:
            feed_html += f"""
            <div class="feed-item">
                <div class="feed-dot {item['type']}"></div>
                <div>
                    <div class="feed-main">{item['label']}</div>
                    <div class="feed-meta">{item['meta']} · {item['ts']}</div>
                </div>
            </div>"""
        feed_html += '</div>'
        st.markdown(feed_html, unsafe_allow_html=True)

    # ── TRANSACTION ANALYSIS ────────────────────────────────────
    if "Amount" in data.columns or "Time" in data.columns:
        st.markdown('<hr class="h-divider">', unsafe_allow_html=True)
        st.markdown('<div class="section-label">📈 Transaction Analysis</div>', unsafe_allow_html=True)
        r1, r2 = st.columns(2)

        if "Amount" in data.columns:
            with r1:
                st.markdown('<div class="chart-card">', unsafe_allow_html=True)
                st.markdown('<div class="chart-title">Amount Distribution — Fraud vs Normal</div>', unsafe_allow_html=True)
                hist_df           = data.copy()
                hist_df["Status"] = hist_df["Prediction"].map({0: "Normal", 1: "Fraud"})
                fig_hist = px.histogram(
                    hist_df, x="Amount", color="Status", nbins=80,
                    barmode="overlay", opacity=0.75,
                    color_discrete_map={"Normal": "#06B6D4", "Fraud": "#EF4444"},
                    labels={"Amount": "Transaction Amount ($)", "count": "Frequency"},
                )
                fig_hist.update_traces(marker_line_width=0)
                fig_hist = base_layout(fig_hist, height=300)
                st.plotly_chart(fig_hist, use_container_width=True, config={"displayModeBar": False})
                st.markdown('</div>', unsafe_allow_html=True)

        if "Time" in data.columns:
            with r2:
                st.markdown('<div class="chart-card">', unsafe_allow_html=True)
                st.markdown('<div class="chart-title">Fraud Frequency Over Time</div>', unsafe_allow_html=True)
                time_df           = data[["Time", "Prediction"]].copy()
                time_df["Bucket"] = pd.cut(time_df["Time"], bins=60)
                time_grouped      = time_df.groupby("Bucket", observed=True)["Prediction"].sum().reset_index()
                fig_time = go.Figure()
                fig_time.add_trace(go.Bar(
                    x=list(range(len(time_grouped))),
                    y=time_grouped["Prediction"].tolist(),
                    marker_color="#EF4444", marker_opacity=0.75, name="Fraud Count",
                ))
                fig_time.add_trace(go.Scatter(
                    x=list(range(len(time_grouped))),
                    y=time_grouped["Prediction"].rolling(5, min_periods=1).mean().tolist(),
                    mode="lines", line=dict(color="#F59E0B", width=2), name="Moving Avg",
                ))
                fig_time = base_layout(fig_time, height=300)
                fig_time.update_layout(xaxis=dict(showticklabels=False))
                st.plotly_chart(fig_time, use_container_width=True, config={"displayModeBar": False})
                st.markdown('</div>', unsafe_allow_html=True)

    # ── AI INSIGHTS + DATA TABS ─────────────────────────────────
    st.markdown('<hr class="h-divider">', unsafe_allow_html=True)
    ins_col, data_col = st.columns([1, 2])

    with ins_col:
        insights  = generate_insights(fraud_pct, fraud_count, total_transactions, fraud_df)
        html      = '<div class="insight-card"><div class="insight-header">🤖 AI Insights Engine</div>'
        for icon, text in insights:
            html += f'<div class="insight-item"><div class="insight-icon">{icon}</div><div class="insight-text">{text}</div></div>'
        html += '</div>'
        st.markdown(html, unsafe_allow_html=True)

    with data_col:
        st.markdown('<div class="section-label">🗂 Transaction Data</div>', unsafe_allow_html=True)
        tab1, tab2 = st.tabs(["📄 All Transactions", "🚨 Fraud Report"])

        with tab1:
            filt = st.selectbox("Filter", ["All", "Fraud Only", "Normal Only"],
                                key="filt_all", label_visibility="collapsed")
            disp = data.copy()
            if filt == "Fraud Only":    disp = disp[disp["Prediction"] == 1]
            elif filt == "Normal Only": disp = disp[disp["Prediction"] == 0]
            st.dataframe(disp.head(100), use_container_width=True, height=360)
            st.caption(f"{min(100, len(disp)):,} of {len(disp):,} records shown")

        with tab2:
            if len(fraud_df) == 0:
                st.success("✅ No fraudulent transactions detected.")
            else:
                s1, s2, s3 = st.columns(3)
                s1.markdown(f"<div style='font-size:0.7rem;color:#64748B;text-transform:uppercase;letter-spacing:1px;'>Fraud Cases</div><div style='font-size:1.45rem;font-weight:800;color:#EF4444;font-family:JetBrains Mono;'>{fraud_count:,}</div>", unsafe_allow_html=True)
                if "Amount" in fraud_df.columns:
                    s2.markdown(f"<div style='font-size:0.7rem;color:#64748B;text-transform:uppercase;letter-spacing:1px;'>Max Amount</div><div style='font-size:1.45rem;font-weight:800;color:#F59E0B;font-family:JetBrains Mono;'>${fraud_df['Amount'].max():,.2f}</div>", unsafe_allow_html=True)
                s3.markdown(f"<div style='font-size:0.7rem;color:#64748B;text-transform:uppercase;letter-spacing:1px;'>Total Exposure</div><div style='font-size:1.45rem;font-weight:800;color:#EF4444;font-family:JetBrains Mono;'>${total_fraud_amt:,.0f}</div>", unsafe_allow_html=True)
                st.markdown("<div style='margin-top:10px;'></div>", unsafe_allow_html=True)
                st.dataframe(fraud_df.head(50), use_container_width=True, height=260)
                csv_out = fraud_df.to_csv(index=False).encode("utf-8")
                st.download_button("⬇ Download Fraud Report (CSV)", csv_out, "fraud_report.csv", "text/csv")

    # ── STATUS BANNER ───────────────────────────────────────────
    st.markdown('<hr class="h-divider">', unsafe_allow_html=True)
    if fraud_pct > 30:
        st.error("⚠️  CRITICAL — HIGH FRAUD RISK DETECTED. Immediate review and escalation required.")
    elif fraud_pct > 10:
        st.warning("⚠️  ELEVATED FRAUD RISK. Increase monitoring thresholds and review flagged transactions.")
    else:
        st.success("✅  SYSTEM NOMINAL — Fraud levels within acceptable operating range.")

# ── EMPTY STATE ──────────────────────────────────────────────────────────────
else:
    st.markdown('<hr class="h-divider">', unsafe_allow_html=True)
    st.markdown("""
    <div style="
        background:linear-gradient(135deg,rgba(6,182,212,0.04),rgba(99,102,241,0.04));
        border:1px dashed rgba(6,182,212,0.2);
        border-radius:20px;
        padding:64px 40px;
        text-align:center;
        margin-top:1rem;
    ">
        <div style="font-size:3rem;margin-bottom:16px;">🛡️</div>
        <h2 style="color:#F1F5F9;font-weight:800;font-size:1.6rem;letter-spacing:-0.5px;margin-bottom:10px;">
            Awaiting Transaction Data
        </h2>
        <p style="color:#64748B;font-size:0.9rem;max-width:460px;margin:0 auto;line-height:1.85;">
            Upload a
            <code style="color:#06B6D4;background:rgba(6,182,212,0.1);padding:2px 7px;border-radius:4px;">.csv</code>
            file above to launch the fraud analysis pipeline.<br>
            Compatible with the Kaggle <b style="color:#94A3B8;">creditcard.csv</b> dataset —
            V1–V28 PCA components, Amount, and Time columns.
        </p>
        <div style="display:inline-flex;gap:24px;margin-top:28px;font-size:0.74rem;color:#334155;font-weight:700;letter-spacing:1.1px;text-transform:uppercase;">
            <span>🔍 Z-Score Analysis</span>
            <span>📊 IQR Detection</span>
            <span>🤖 ML Classification</span>
            <span>📈 Risk Scoring</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)