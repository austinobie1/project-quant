import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(page_title="QUANT Command Center", layout="wide")

st.title("QUANT - Trading Intelligence Command Center")
st.caption(f"Phase 5 Functionally Complete • {datetime.now().strftime('%Y-%m-%d %H:%M UTC')}")

col1, col2, col3, col4 = st.columns(4)
col1.metric("Phase", "5", "Complete")
col2.metric("Promotion Gate", "Active")
col3.metric("Lifecycle", "S0–SX")
col4.metric("Data Sources", "3")

st.divider()

tab1, tab2 = st.tabs(["Overview", "Validation"])

with tab1:
    st.subheader("System Overview")
    st.success("Phase 5 Advanced Quantitative Validation is functionally complete.")
    st.info("Promotion gate active. No strategies currently meet the criteria.")

with tab2:
    st.subheader("Validation Status")
    st.write("- Parameter sensitivity: done")
    st.write("- Bootstrap CI: done")
    st.write("- Robustness (cost/delay): done")
    st.write("- Ranking with risk overrides: done")
    st.write("- Lifecycle states: done")
    st.write("- No strategies promoted")

st.sidebar.header("Project QUANT")
