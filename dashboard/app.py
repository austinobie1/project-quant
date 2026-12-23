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

# Custom dark theme styling
st.markdown("""
<style>
    .stApp {
        background-color: #0e1117;
        color: #fafafa;
    }
    .metric-card {
        background-color: #1e1e1e;
        padding: 1rem;
        border-radius: 0.5rem;
        border: 1px solid #333;
    }
    h1, h2, h3 {
        color: #00d4ff;
    }
</style>
""", unsafe_allow_html=True)

st.title("📊 QUANT - Trading Intelligence Command Center")
st.caption(f"Phase 1 Complete • Last updated: {datetime.now().strftime('%Y-%m-%d %H:%M UTC')}")

# Metrics row
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric("Current Phase", "1", "Foundation")
with col2:
    st.metric("System Status", "Operational", "Ready")
with col3:
    st.metric("Vault Notes", "Structured", "Active")
with col4:
    st.metric("Next Phase", "2", "Market Data")

st.divider()

tab1, tab2, tab3, tab4 = st.tabs(["Command Center", "Research", "Strategies", "System"])

with tab1:
    st.subheader("System Overview")
    st.info("Project QUANT foundation is complete. Obsidian vault is the primary knowledge store. Dashboard is now prepared for deployment.")
    
    # Sample equity placeholder
    dates = pd.date_range("2026-01-01", periods=20)
    equity = 10000 + pd.Series(range(20)) * 50
    st.line_chart(pd.DataFrame({"Equity": equity}, index=dates), use_container_width=True)
    st.caption("Sample equity curve (will show real paper trading results in later phases)")

with tab2:
    st.subheader("Research Queue")
    st.warning("No active research tasks yet.")
    st.write("Phase 2 will begin populating experiments and hypotheses into the vault and here.")

with tab3:
    st.subheader("Strategy Leaderboard")
    st.info("No strategies validated yet. Baseline research starts in Phase 3.")

with tab4:
    st.subheader("System Information")
    st.json({
        "phase": 1,
        "vault": "QUANT - Trading Intelligence Vault",
        "database": "SQLite (operational)",
        "deployment": "Ready for Streamlit Cloud / public hosting"
    })

st.sidebar.header("Project QUANT")
st.sidebar.write("Autonomous Quantitative Research Laboratory")
st.sidebar.divider()
st.sidebar.write("**Status**: Foundation complete")
st.sidebar.write("**Knowledge**: Obsidian vault")
st.sidebar.write("**Access**: This dashboard")
