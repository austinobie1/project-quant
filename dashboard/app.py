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

tab1, tab2, tab3 = st.tabs(["Overview", "Regime Test", "Walk-Forward"])

with tab1:
    st.success("Regime-conditioned test completed on SPY.")
    st.info("Low-volatility periods favored all strategies. No strategy promoted.")

with tab2:
    st.subheader("Volatility Regime Split — SPY")
    st.caption("Split on median 20-day realized volatility (12.28%). Diagnostic only.")
    st.dataframe(pd.DataFrame([
        {"Regime": "High Vol", "Strategy": "Buy & Hold", "Return": "53.32%", "Sharpe": 1.41},
        {"Regime": "High Vol", "Strategy": "SMA 50/200", "Return": "11.59%", "Sharpe": 0.70},
        {"Regime": "High Vol", "Strategy": "Mean Rev 20d/2%", "Return": "8.73%", "Sharpe": 0.49},
        {"Regime": "Low Vol", "Strategy": "Buy & Hold", "Return": "61.25%", "Sharpe": 2.44},
        {"Regime": "Low Vol", "Strategy": "SMA 50/200", "Return": "18.19%", "Sharpe": 1.18},
        {"Regime": "Low Vol", "Strategy": "Mean Rev 20d/2%", "Return": "16.59%", "Sharpe": 1.47},
    ]), use_container_width=True)
    st.warning("Regime labels use full-sample information. Not yet a point-in-time filter.")

with tab3:
    st.subheader("Walk-Forward Ranking")
    st.dataframe(pd.DataFrame([
        {"Rank": 1, "Strategy": "Buy & Hold", "OOS Compounded": "37.83%", "Score": 0.511},
        {"Rank": 2, "Strategy": "Mean Reversion", "OOS Compounded": "1.79%", "Score": 0.183},
        {"Rank": 3, "Strategy": "SMA 50/200", "OOS Compounded": "0.00%", "Score": 0.000},
    ]), use_container_width=True)

st.sidebar.title("QUANT")
st.sidebar.write("Evidence-driven research laboratory")
