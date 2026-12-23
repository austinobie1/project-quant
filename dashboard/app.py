import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(page_title="QUANT Command Center", layout="wide")

st.title("QUANT - Trading Intelligence Command Center")
st.caption(f"Uncertainty Documented • {datetime.now().strftime('%Y-%m-%d %H:%M UTC')}")

col1, col2, col3, col4 = st.columns(4)
col1.metric("Phase", "5", "Validation")
col2.metric("Uncertainty", "Documented")
col3.metric("Robustness", "Present")
col4.metric("Data Sources", "3")

st.divider()

tab1, tab2 = st.tabs(["Overview", "Research"])

with tab1:
    st.subheader("System Overview")
    st.success("Bootstrap CI, robustness, ranking, and registry in place.")
    st.info("Promotion requires lower CI bound to clear threshold. No strategies promoted.")

with tab2:
    st.subheader("Research Status")
    st.write("- Statistical uncertainty: bootstrap CI documented")
    st.write("- Dual Momentum previously rejected on CI")
    st.write("- No strategies promoted")

st.sidebar.header("Project QUANT")
