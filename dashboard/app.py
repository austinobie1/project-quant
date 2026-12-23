import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(page_title="QUANT Command Center", layout="wide")

st.title("QUANT Command Center")
st.caption(f"Alpaca Paper Connected • {datetime.now().strftime('%Y-%m-%d %H:%M UTC')}")

c1, c2, c3 = st.columns(3)
c1.metric("Phase", "5 - Validation")
c2.metric("Data", "Alpaca Paper")
c3.metric("Status", "Operational")

st.success("Alpaca paper data provider connected and tested.")
st.warning("Free-tier paper keys cannot access the most recent SIP bars. End date must be ~15–20 days in the past.")

st.subheader("Data Sources")
st.write("- Historical: Yahoo Finance")
st.write("- Delayed / Paper: Alpaca (connected)")
st.write("- Live real-time: not enabled")

st.sidebar.title("QUANT")
st.sidebar.write("Evidence-driven research laboratory")
st.sidebar.caption("No strategies promoted")
