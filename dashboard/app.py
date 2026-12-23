import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(page_title="QUANT Command Center", layout="wide")

st.title("QUANT Command Center")
st.caption(f"Phase 5 In Progress • {datetime.now().strftime('%Y-%m-%d %H:%M UTC')}")

c1, c2, c3, c4 = st.columns(4)
c1.metric("Phase", "5 - Validation")
c2.metric("Phase 4", "Complete")
c3.metric("Status", "Operational")
c4.metric("Vault", "Primary")

tab1, tab2 = st.tabs(["Overview", "Sensitivity"])

with tab1:
    st.success("Phase 4 agents complete. Phase 5 parameter sensitivity started.")
    st.info("Dual Momentum shows wide Sharpe variation across parameters. Not promoted.")

with tab2:
    st.subheader("Dual Momentum Sensitivity — SPY")
    st.caption("Lookback 40/60/90 × SMA 100/150/200. Lagged signals. 5 bps costs.")
    st.dataframe(pd.DataFrame([
        {"Lookback": 40, "SMA": 100, "Return": "18.66%", "Sharpe": 0.66, "Max DD": "-8.45%"},
        {"Lookback": 40, "SMA": 150, "Return": "21.16%", "Sharpe": 0.78, "Max DD": "-8.05%"},
        {"Lookback": 40, "SMA": 200, "Return": "15.53%", "Sharpe": 0.62, "Max DD": "-8.05%"},
        {"Lookback": 60, "SMA": 100, "Return": "37.64%", "Sharpe": 1.13, "Max DD": "-8.41%"},
        {"Lookback": 60, "SMA": 150, "Return": "42.33%", "Sharpe": 1.31, "Max DD": "-5.07%"},
        {"Lookback": 60, "SMA": 200, "Return": "26.62%", "Sharpe": 0.95, "Max DD": "-5.07%"},
        {"Lookback": 90, "SMA": 100, "Return": "35.49%", "Sharpe": 1.06, "Max DD": "-8.41%"},
        {"Lookback": 90, "SMA": 150, "Return": "33.10%", "Sharpe": 1.00, "Max DD": "-7.96%"},
        {"Lookback": 90, "SMA": 200, "Return": "15.85%", "Sharpe": 0.56, "Max DD": "-10.26%"},
    ]), use_container_width=True)
    st.warning("Sharpe range 0.56–1.31. Parameter sensitive. Not promoted.")

st.sidebar.title("QUANT")
st.sidebar.write("Evidence-driven research laboratory")
