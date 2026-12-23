import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(page_title="QUANT Command Center", layout="wide")

st.title("QUANT - Trading Intelligence Command Center")
st.caption(f"Last updated: {datetime.now().strftime('%Y-%m-%d %H:%M UTC')}")

# Status metrics
col1, col2, col3, col4 = st.columns(4)
col1.metric("Current Phase", "6", "Scaffold")
col2.metric("Phase 5", "Complete")
col3.metric("Data Sources", "3")
col4.metric("Strategies Promoted", "0")

st.divider()

tab1, tab2, tab3, tab4 = st.tabs(["Overview", "Data", "Research", "Validation"])

with tab1:
    st.subheader("System Status")
    st.success("Foundation operational. Research discipline maintained.")
    st.info("No strategies have been promoted. Negative findings retained.")
    st.write("**Completed phases:** 0–5")
    st.write("**Current:** Phase 6 scaffolding (Level II deferred)")
    st.write("**Deferred:** Real-time SIP, live AI provider, paid Level II")

with tab2:
    st.subheader("Data Sources")
    st.write("- **Yahoo Finance** — historical daily bars")
    st.write("- **Alpaca Paper** — delayed SIP bars")
    st.write("- **Finnhub** — free-tier real-time quotes")
    st.warning("True Level II order book data requires a paid source.")

with tab3:
    st.subheader("Research Status")
    st.write("- Multiple baselines tested (SMA, mean reversion, dual momentum, breakouts)")
    st.write("- Walk-forward and regime tests completed")
    st.write("- Dual Momentum shows parameter sensitivity and cost stress failure")
    st.write("- All findings documented in the Obsidian vault")
    st.write("- No strategies meet promotion criteria")

with tab4:
    st.subheader("Validation & Risk")
    st.write("- Parameter sensitivity analysis")
    st.write("- Bootstrap confidence intervals")
    st.write("- Robustness checks (cost and delay stress)")
    st.write("- Promotion gate (human review required)")
    st.write("- Strategy lifecycle states (S0–S9 + SX)")
    st.write("- Ranking framework with risk overrides")
    st.write("- Position sizing module")
    st.error("No strategies currently eligible for promotion.")

st.sidebar.title("Project QUANT")
st.sidebar.caption("Autonomous Quantitative Research Laboratory")
st.sidebar.write("**Principles**")
st.sidebar.write("- Research first")
st.sidebar.write("- Validate everything")
st.sidebar.write("- Retain negative findings")
st.sidebar.write("- No auto-promotion")
st.sidebar.divider()
st.sidebar.write("**Next**")
st.sidebar.write("Phase 6: Level II scaffolding")
st.sidebar.write("Paid data source: later")
