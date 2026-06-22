import streamlit as st
from pathlib import Path
import pandas as pd
from app.common.database import engine
from pipelines.run_stackoverflow_tags_pipeline import run_stackoverflow_tags_pipeline

st.set_page_config(
    page_title="Pipeline Monitor | StackPulse",
    page_icon="⚙️",
    layout="wide"
)

st.title("Pipeline Monitor")
st.subheader("Data Process Visibility")

st.write(
    """
    This module shows and controls the current local data pipeline:
    extraction from BigQuery, raw file creation, PostgreSQL loading and execution history.
    """
)

raw_file = Path("data/raw/stackoverflow_tags.csv")

col1, col2, col3, col4 = st.columns(4)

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

with col4:
    try:
        df_last = pd.read_sql(
            """
            SELECT status
            FROM pipeline_runs
            ORDER BY started_at DESC
            LIMIT 1;
            """,
            engine
        )

        if df_last.empty:
            st.metric("Last Run Status", "No runs")
        else:
            st.metric("Last Run Status", df_last.iloc[0]["status"])
    except Exception:
        st.metric("Last Run Status", "No runs")

st.divider()

st.markdown("### Pipeline Control")

limit = st.slider(
    "Records to extract from Stack Overflow tags",
    min_value=100,
    max_value=5000,
    value=1000,
    step=100
)

if st.button("Run Stack Overflow Tags Pipeline", type="primary"):
    with st.spinner("Running pipeline..."):
        result = run_stackoverflow_tags_pipeline(limit=limit)

    if result["status"] == "success":
        st.success(
            f"Pipeline completed. Records processed: {result['records_processed']:,}"
        )
    else:
        st.error(f"Pipeline failed: {result['message']}")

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
        ↓
Pipeline Execution History
    """,
    language="text"
)

st.divider()

st.markdown("### Execution History")

try:
    history = pd.read_sql(
        """
        SELECT
            id,
            pipeline_name,
            status,
            started_at,
            finished_at,
            records_processed,
            error_message
        FROM pipeline_runs
        ORDER BY started_at DESC
        LIMIT 20;
        """,
        engine
    )

    st.dataframe(history, use_container_width=True)

except Exception:
    st.info("No pipeline execution history found yet. Run the pipeline first.")
