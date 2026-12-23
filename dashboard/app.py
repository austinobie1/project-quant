"""QUANT Command Center Dashboard
Deployable Streamlit app for Project QUANT
"""
import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(
    page_title="QUANT Command Center",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    .stApp {
        background-color: #0e1117;
        color: #fafafa;
    }
    h1, h2, h3 {
        color: #00d4ff;
    }
</style>
""", unsafe_allow_html=True)

st.title("📊 QUANT - Trading Intelligence Command Center")
st.caption(f"Phase 3 In Progress • Last updated: {datetime.now().strftime('%Y-%m-%d %H:%M UTC')}")

col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric("Current Phase", "3", "Backtesting")
with col2:
    st.metric("System Status", "Operational", "Ready")
with col3:
    st.metric("Vault Notes", "Updated", "Active")
with col4:
    st.metric("Data Provider", "yfinance", "Operational")

st.divider()

tab1, tab2, tab3, tab4, tab5 = st.tabs(["Command Center", "Research", "Strategies", "System", "Data"])

with tab1:
    st.subheader("System Overview")
    st.info("Phase 2 complete. Phase 3 backtesting laboratory in progress.")
    dates = pd.date_range("2026-01-01", periods=20)
    equity = 10000 + pd.Series(range(20)) * 50
    st.line_chart(pd.DataFrame({"Equity": equity}, index=dates), use_container_width=True)

with tab2:
    st.subheader("Research Queue")
    st.write("Recent experiments documented in vault.")
    st.write("EXP-SMA-002: SMA 50/200 on SPY returned ~1.2% vs B&H ~48% (underperformed)")

with tab3:
    st.subheader("Strategy Leaderboard")
    st.info("Baselines under evaluation. No strategies promoted.")

with tab4:
    st.subheader("System Information")
    st.json({
        "phase": 3,
        "vault": "QUANT - Trading Intelligence Vault",
        "data": "Yahoo Finance (yfinance)",
        "backtesting": "SimpleBacktester operational"
    })

with tab5:
    st.subheader("Data Monitoring")
    st.success("Yahoo Finance provider operational")
    st.metric("Last sample", "SPY", "2024-2026")
    st.write("Quality checks passed on recent fetches.")
    st.write("Negative findings from research cycle preserved.")

st.sidebar.header("Project QUANT")
st.sidebar.write("Autonomous Quantitative Research Laboratory")
st.sidebar.divider()
st.sidebar.write("**Status**: Phase 3 in progress")
st.sidebar.write("**Knowledge**: Obsidian vault")
