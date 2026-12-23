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
    st.info("Phase 3: additional baselines (relative strength, opening range) implemented.")
    dates = pd.date_range("2026-01-01", periods=20)
    equity = 10000 + pd.Series(range(20)) * 50
    st.line_chart(pd.DataFrame({"Equity": equity}, index=dates))

with tab2:
    st.subheader("Research Findings")
    st.write("Documented in vault:")
    st.write("- Walk-forward completed")
    st.write("- Ranking and PIT regime classifier in place")
    st.write("- Relative strength and ORB baselines added")
    st.write("- No strategies promoted")

with tab3:
    st.subheader("System Information")
    st.json({
        "phase": 3,
        "vault": "QUANT - Trading Intelligence Vault",
        "baselines": "SMA, MeanRev, RelStr, ORB",
        "status": "Operational"
    })

st.sidebar.header("Project QUANT")
