"""QUANT Command Center — Streamlit Cloud"""
import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(
    page_title="QUANT Command Center",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
.stApp { background-color: #0e1117; color: #fafafa; }
h1, h2, h3 { color: #00d4ff; }
</style>
""", unsafe_allow_html=True)

st.title("QUANT Command Center")
st.caption(f"Phase 3 In Progress | {datetime.now().strftime('%Y-%m-%d %H:%M UTC')}")

c1, c2, c3, c4 = st.columns(4)
c1.metric("Phase", "3 - Backtesting")
c2.metric("Status", "Operational")
c3.metric("Data", "SPY / QQQ / AAPL")
c4.metric("Vault", "Primary")

tab1, tab2, tab3 = st.tabs(["Overview", "Data Monitor", "Strategy Lab"])

with tab1:
    st.success("Phase 2 data layer and Phase 3 backtesting are operational.")
    st.info("Baseline results are in the Strategy Lab tab.")
    dates = pd.date_range("2026-01-01", periods=20)
    equity = 10000 + pd.Series(range(20)) * 50
    st.line_chart(pd.DataFrame({"Equity": equity}, index=dates))

with tab2:
    st.subheader("Data Monitor")
    st.dataframe(pd.DataFrame([
        {"Symbol": "SPY", "Rows": 747, "Quality": "passed"},
        {"Symbol": "QQQ", "Rows": 747, "Quality": "passed"},
        {"Symbol": "AAPL", "Rows": 747, "Quality": "passed"},
    ]), use_container_width=True)

with tab3:
    st.subheader("Baseline Comparison - SPY")
    st.dataframe(pd.DataFrame([
        {"Strategy": "Buy & Hold", "Total Return": "60.27%", "Sharpe": 1.06, "Max DD": "-18.76%", "Trades": 1},
        {"Strategy": "SMA 50/200", "Total Return": "9.73%", "Sharpe": 0.29, "Max DD": "-18.76%", "Trades": 3},
        {"Strategy": "Mean Reversion 20d/2%", "Total Return": "17.99%", "Sharpe": 0.60, "Max DD": "-10.31%", "Trades": 44},
    ]), use_container_width=True)
    st.warning("SMA underperformed buy-and-hold. Findings retained in vault.")

st.sidebar.title("QUANT")
st.sidebar.write("Evidence-driven research laboratory")
