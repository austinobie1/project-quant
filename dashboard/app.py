import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(page_title="QUANT Command Center", layout="wide")

st.title("QUANT - Trading Intelligence Command Center")
st.caption(f"Acceptance Gaps Closing • {datetime.now().strftime('%Y-%m-%d %H:%M UTC')}")

col1, col2, col3, col4 = st.columns(4)
col1.metric("Phase", "5", "Validation")
col2.metric("Phase 4", "Improved", "Vault writes")
col3.metric("Bootstrap", "Added", "Sharpe CI")
col4.metric("Knowledge", "Obsidian Vault")

st.divider()

tab1, tab2 = st.tabs(["Overview", "Research"])

with tab1:
    st.subheader("System Overview")
    st.success("Phase 4 orchestrator now writes real vault notes.")
    st.info("Phase 5: Bootstrap confidence intervals for Sharpe added.")
    dates = pd.date_range("2026-01-01", periods=20)
    equity = 10000 + pd.Series(range(20)) * 50
    st.line_chart(pd.DataFrame({"Equity": equity}, index=dates))

with tab2:
    st.subheader("Research Findings")
    st.write("Acceptance criteria gaps addressed:")
    st.write("- Phase 4: autonomous documentation via orchestrator")
    st.write("- Phase 5: bootstrap Sharpe CI utility")
    st.write("- No strategies promoted")

st.sidebar.header("Project QUANT")
