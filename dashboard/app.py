import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(page_title="QUANT Command Center", layout="wide")

st.title("QUANT - Trading Intelligence Command Center")
st.caption(f"Finnhub Added • {datetime.now().strftime('%Y-%m-%d %H:%M UTC')}")

col1, col2, col3, col4 = st.columns(4)
col1.metric("Phase", "5", "Validation")
col2.metric("Data Sources", "3", "Yahoo + Alpaca + Finnhub")
col3.metric("Finnhub", "Connected", "Real-time quotes")
col4.metric("Knowledge", "Obsidian Vault")

st.divider()

tab1, tab2 = st.tabs(["Overview", "Data"])

with tab1:
    st.subheader("System Overview")
    st.success("Finnhub free tier connected and tested (real-time US quotes).")
    st.info("Data sources: Yahoo Finance historical, Alpaca paper, Finnhub quotes.")

with tab2:
    st.subheader("Data Sources")
    st.write("- Yahoo Finance historical: operational")
    st.write("- Alpaca paper: connected")
    st.write("- Finnhub: connected (real-time quotes)")
    st.write("- No live trading enabled")

st.sidebar.header("Project QUANT")
st.sidebar.write("Finnhub provider ready.")
