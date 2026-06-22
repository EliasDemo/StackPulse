import streamlit as st
from pathlib import Path
import pandas as pd
from app.common.database import engine

st.set_page_config(
    page_title="Pipeline Monitor | StackPulse",
    page_icon="⚙️",
    layout="wide"
)

st.title("Pipeline Monitor")
st.subheader("Data Process Visibility")

st.write(
    """
    This module shows the current status of the local data pipeline:
    extraction from BigQuery, raw file creation and PostgreSQL loading.
    """
)

raw_file = Path("data/raw/stackoverflow_tags.csv")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Raw CSV Exists", "Yes" if raw_file.exists() else "No")

with col2:
    if raw_file.exists():
        st.metric("Raw CSV Size KB", round(raw_file.stat().st_size / 1024, 2))
    else:
        st.metric("Raw CSV Size KB", 0)

with col3:
    try:
        df_count = pd.read_sql("SELECT COUNT(*) AS total FROM stackoverflow_tags;", engine)
        st.metric("PostgreSQL Rows", f"{int(df_count.iloc[0]['total']):,}")
    except Exception:
        st.metric("PostgreSQL Rows", "Table not found")

st.divider()

st.markdown("### Current Pipeline Flow")

st.code(
    """
BigQuery Public Dataset
        ↓
Python Extractor
        ↓
data/raw/stackoverflow_tags.csv
        ↓
PostgreSQL table: stackoverflow_tags
        ↓
Streamlit Dashboard
    """,
    language="text"
)

st.info("Next phase: this page will include execution history, run status, logs, errors and Airflow integration.")
