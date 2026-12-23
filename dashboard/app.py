import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(page_title="QUANT Command Center", layout="wide")

st.title("QUANT - Trading Intelligence Command Center")
st.caption(f"Phase 4 Foundations Complete • {datetime.now().strftime('%Y-%m-%d %H:%M UTC')}")

col1, col2, col3, col4 = st.columns(4)
col1.metric("Phase", "4", "Agents")
col2.metric("Status", "Operational")
col3.metric("Baselines", "10+", "Tested")
col4.metric("Knowledge", "Obsidian Vault")

st.divider()

tab1, tab2, tab3 = st.tabs(["Overview", "Research", "System"])

with tab1:
    st.subheader("System Overview")
    st.info("Phase 3 complete. Phase 4 agent foundations in place (orchestrator, MockAIProvider, agent stubs).")
    dates = pd.date_range("2026-01-01", periods=20)
    equity = 10000 + pd.Series(range(20)) * 50
    st.line_chart(pd.DataFrame({"Equity": equity}, index=dates))

with tab2:
    st.subheader("Research Findings")
    st.write("All findings retained in vault:")
    st.write("- Multiple baselines tested (SMA, MR, Dual Momentum, Breakouts, etc.)")
    st.write("- Walk-forward and ranking completed")
    st.write("- Phase 4: bounded research cycle operational")
    st.write("- No strategies promoted")

with tab3:
    st.subheader("System Information")
    st.json({
        "phase": 4,
        "vault": "QUANT - Trading Intelligence Vault",
        "agents": "ResearchDirector, KnowledgeLibrarian, AdversarialReviewer",
        "status": "Operational"
    })

st.sidebar.header("Project QUANT")
