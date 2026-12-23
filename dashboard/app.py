import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(page_title="QUANT Command Center", layout="wide")

st.title("QUANT - Trading Intelligence Command Center")
st.caption(f"Phase 3 In Progress • {datetime.now().strftime('%Y-%m-%d %H:%M UTC')}")

col1, col2, col3, col4 = st.columns(4)
col1.metric("Phase", "3", "Backtesting")
col2.metric("Status", "Operational")
col3.metric("Data", "Yahoo Finance")
col4.metric("Knowledge", "Obsidian Vault")

st.divider()

tab1, tab2, tab3 = st.tabs(["Overview", "Research", "System"])

with tab1:
    st.subheader("System Overview")
    st.info("Phase 3 backtesting laboratory in progress. Walk-forward validation added.")
    dates = pd.date_range("2026-01-01", periods=20)
    equity = 10000 + pd.Series(range(20)) * 50
    st.line_chart(pd.DataFrame({"Equity": equity}, index=dates))

with tab2:
    st.subheader("Research Findings")
    st.write("Recent experiments (documented in vault):")
    st.write("- SMA 50/200 underperformed buy-and-hold on full sample")
    st.write("- Mean reversion 20d better risk-adjusted in sample")
    st.write("- Walk-forward (252/63): SMA inactive in short windows; MR modest positive avg return")
    st.write("All findings retained, including negative results.")

with tab3:
    st.subheader("System Information")
    st.json({
        "phase": 3,
        "vault": "QUANT - Trading Intelligence Vault",
        "data_provider": "Yahoo Finance",
        "backtesting": "SimpleBacktester + walk-forward",
        "status": "Operational"
    })

st.sidebar.header("Project QUANT")
st.sidebar.write("Autonomous Quantitative Research Laboratory")
