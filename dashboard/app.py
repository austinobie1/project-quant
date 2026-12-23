import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(page_title="QUANT Command Center", layout="wide")

st.title("QUANT Command Center")
st.caption(f"Phase 3 • {datetime.now().strftime('%Y-%m-%d %H:%M UTC')}")

c1, c2, c3, c4 = st.columns(4)
c1.metric("Phase", "3 - Backtesting")
c2.metric("Status", "Operational")
c3.metric("Data", "SPY / QQQ / AAPL")
c4.metric("Vault", "Primary")

tab1, tab2 = st.tabs(["Overview", "Baselines"])

with tab1:
    st.success("Phase 3 continues: baselines expanded.")
    st.info("Relative strength baseline added. No strategies promoted.")

with tab2:
    st.subheader("Current Baselines")
    st.write("- Buy & Hold")
    st.write("- SMA 50/200")
    st.write("- Mean Reversion 20d")
    st.write("- Relative Strength (20d return > 0)")
    st.write("- Point-in-time regime conditional")
    st.warning("All findings retained. SMA and simple momentum have underperformed out-of-sample.")

st.sidebar.title("QUANT")
st.sidebar.write("Evidence-driven research laboratory")
