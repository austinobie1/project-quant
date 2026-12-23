import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(page_title="QUANT Command Center", layout="wide")

st.title("QUANT - Trading Intelligence Command Center")
st.caption(f"Robustness Helper Added • {datetime.now().strftime('%Y-%m-%d %H:%M UTC')}")

col1, col2, col3, col4 = st.columns(4)
col1.metric("Phase", "5", "Validation")
col2.metric("Robustness", "Added")
col3.metric("Ranking", "Present")
col4.metric("Data Sources", "3")

st.divider()

tab1, tab2 = st.tabs(["Overview", "Research"])

with tab1:
    st.subheader("System Overview")
    st.success("Robustness checks, ranking, registry, and position sizing in place.")
    st.info("No automatic promotion. External items deferred.")

with tab2:
    st.subheader("Research Status")
    st.write("- Robustness flags: low Sharpe, high DD, negative return")
    st.write("- Ranking: present")
    st.write("- No strategies promoted")

st.sidebar.header("Project QUANT")
