import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(page_title="QUANT Command Center", layout="wide")

st.title("QUANT Command Center")
st.caption(f"Updated {datetime.now().strftime('%Y-%m-%d %H:%M UTC')}")

st.success("Dashboard is running.")
st.metric("Phase", "6")
st.info("Phase 6 scaffolding in progress. Level II deferred.")

st.line_chart(pd.DataFrame({"progress": list(range(10))}))

st.sidebar.write("Project QUANT")
