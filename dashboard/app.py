import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(page_title="QUANT Command Center", layout="wide")

st.title("QUANT - Trading Intelligence Command Center")
st.caption(f"Phase 4 Complete • Phase 5 Starting • {datetime.now().strftime('%Y-%m-%d %H:%M UTC')}")

col1, col2, col3, col4 = st.columns(4)
col1.metric("Phase", "5", "Validation")
col2.metric("Status", "Operational")
col3.metric("Agents", "Phase 4", "Complete")
col4.metric("Knowledge", "Obsidian Vault")

st.divider()

tab1, tab2, tab3 = st.tabs(["Overview", "Research", "System"])

with tab1:
    st.subheader("System Overview")
    st.info("Phase 4 complete. Phase 5 (Advanced Quantitative Validation) starting: parameter sensitivity and robustness testing.")
    dates = pd.date_range("2026-01-01", periods=20)
    equity = 10000 + pd.Series(range(20)) * 50
    st.line_chart(pd.DataFrame({"Equity": equity}, index=dates))

with tab2:
    st.subheader("Research Findings")
    st.write("Phase 4 agents complete:")
    st.write("- ResearchDirector, StrategyArchitect, AdversarialReviewer, KnowledgeLibrarian")
    st.write("- Bounded cycles operational")
    st.write("- Phase 5: parameter sensitivity module added")
    st.write("- No strategies promoted")

with tab3:
    st.subheader("System Information")
    st.json({
        "phase": 5,
        "vault": "QUANT - Trading Intelligence Vault",
        "phase_4": "Complete",
        "status": "Operational"
    })

st.sidebar.header("Project QUANT")
