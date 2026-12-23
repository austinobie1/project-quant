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

tab1, tab2 = st.tabs(["Overview", "PIT Regime Test"])

with tab1:
    st.success("Point-in-time regime classifier tested.")
    st.info("Conditional strategy underperformed static Buy & Hold. Finding retained.")

with tab2:
    st.subheader("Point-in-Time Regime Conditional — SPY")
    st.caption("Regime uses data only through t-1. Mean Reversion in high-vol, Buy & Hold in low-vol.")
    st.dataframe(pd.DataFrame([
        {"Strategy": "Conditional (PIT)", "Return": "25.57%", "Sharpe": 0.66, "Max DD": "-15.40%", "Trades": 56},
        {"Strategy": "Buy & Hold", "Return": "54.85%", "Sharpe": 1.01, "Max DD": "-18.76%", "Trades": 1},
        {"Strategy": "Mean Reversion", "Return": "17.99%", "Sharpe": 0.61, "Max DD": "-10.31%", "Trades": 44},
    ]), use_container_width=True)
    st.warning("Conditional selection did not improve on Buy & Hold. Negative finding documented in vault.")

st.sidebar.title("QUANT")
st.sidebar.write("Evidence-driven research laboratory")
