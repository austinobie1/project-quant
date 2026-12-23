import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(page_title="QUANT Command Center", layout="wide")

st.title("QUANT - Trading Intelligence Command Center")
st.caption(f"Phase 3 Gap Closed • {datetime.now().strftime('%Y-%m-%d %H:%M UTC')}")

col1, col2, col3, col4 = st.columns(4)
col1.metric("Phase", "5", "Validation")
col2.metric("Data Sources", "3")
col3.metric("Position Sizing", "Added")
col4.metric("Knowledge", "Obsidian Vault")

st.divider()

tab1, tab2 = st.tabs(["Overview", "Risk"])

with tab1:
    st.subheader("System Overview")
    st.success("Position sizing module added (fixed fractional + ATR).")
    st.info("Data: Yahoo historical, Alpaca delayed, Finnhub quotes.")

with tab2:
    st.subheader("Risk Modules")
    st.write("- Position sizing: fixed fractional and volatility-based")
    st.write("- Promotion gate: human review required")
    st.write("- No strategies promoted")

st.sidebar.header("Project QUANT")
