import streamlit as st
import pandas as pd
from pathlib import Path
from app.common.ui import load_global_styles
from app.common.api_client import api_get, api_post
from app.common.system_settings import get_setting

st.set_page_config(
    page_title="Pipeline Monitor | StackPulse",
    page_icon="⚙️",
    layout="wide"
)

load_global_styles()

st.title("Pipeline Monitor")
st.subheader("Multi-Pipeline Control Center")

st.write(
    """
    This module controls and monitors StackPulse data pipelines through the FastAPI backend.
    It supports the Stack Overflow tags pipeline and the question-level metrics pipeline.
    """
)

raw_tags_file = Path("data/raw/stackoverflow_tags.csv")
processed_tags_file = Path("data/processed/stackoverflow_tags_clean.csv")
raw_question_file = Path("data/raw/stackoverflow_question_metrics.csv")
processed_question_file = Path("data/processed/stackoverflow_question_metrics_clean.csv")

try:
    tags_status = api_get(
        "/pipeline/status",
        params={"pipeline_name": "stackoverflow_tags_pipeline"}
    )
    question_status = api_get(
        "/pipeline/status",
        params={"pipeline_name": "stackoverflow_question_metrics_pipeline"}
    )
    tags_summary = api_get("/analytics/summary")
    question_summary = api_get("/question-metrics/summary")
except Exception as error:
    st.error(f"API connection error: {error}")
    st.stop()

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Tags Pipeline Status", tags_status.get("status", "No runs"))

with col2:
    st.metric("Question Metrics Status", question_status.get("status", "No runs"))

with col3:
    st.metric("Tags Loaded", f"{tags_summary.get('total_tags', 0):,}")

with col4:
    st.metric("Question Metric Records", f"{question_summary.get('total_records', 0):,}")

st.divider()

tab_tags, tab_question_metrics, tab_history = st.tabs(
    [
        "Tags Pipeline",
        "Question Metrics Pipeline",
        "Execution History"
    ]
)

with tab_tags:
    st.markdown("### Stack Overflow Tags Pipeline")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Raw Tags CSV", "Yes" if raw_tags_file.exists() else "No")

    with col2:
        st.metric("Processed Tags CSV", "Yes" if processed_tags_file.exists() else "No")

    with col3:
        st.metric("PostgreSQL Tags Rows", f"{tags_summary.get('total_tags', 0):,}")

    default_limit = int(get_setting("default_extract_limit", "1000"))

    limit = st.slider(
        "Records to extract from Stack Overflow tags",
        min_value=100,
        max_value=10000,
        value=default_limit,
        step=100
    )

    if st.button("Run Tags Pipeline", type="primary"):
        with st.spinner("Running tags pipeline through FastAPI..."):
            try:
                result = api_post("/pipeline/run-tags", params={"limit": limit})

                if result.get("status") == "success":
                    st.success(
                        f"Tags pipeline completed. Records processed: {result.get('records_processed', 0):,}"
                    )
                else:
                    st.error(f"Tags pipeline failed: {result.get('message')}")

            except Exception as error:
                st.error(f"API execution error: {error}")

    st.markdown("### Tags Pipeline Flow")

    st.code(
        """
BigQuery Stack Overflow Tags
        ↓
data/raw/stackoverflow_tags.csv
        ↓
data/processed/stackoverflow_tags_clean.csv
        ↓
PostgreSQL table: stackoverflow_tags
        ↓
FastAPI
        ↓
Streamlit Dashboard
        """,
        language="text"
    )


with tab_question_metrics:
    st.markdown("### Question Metrics Pipeline")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Raw Question Metrics CSV", "Yes" if raw_question_file.exists() else "No")

    with col2:
        st.metric("Processed Question Metrics CSV", "Yes" if processed_question_file.exists() else "No")

    with col3:
        st.metric("PostgreSQL Metric Rows", f"{question_summary.get('total_records', 0):,}")

    start_year = st.slider(
        "Start year for question metrics extraction",
        min_value=2015,
        max_value=2025,
        value=2020,
        step=1
    )

    if st.button("Run Question Metrics Pipeline", type="primary"):
        with st.spinner("Running question metrics pipeline through FastAPI..."):
            try:
                result = api_post(
                    "/pipeline/run-question-metrics",
                    params={"start_year": start_year}
                )

                if result.get("status") == "success":
                    st.success(
                        f"Question metrics pipeline completed. Records processed: {result.get('records_processed', 0):,}"
                    )
                else:
                    st.error(f"Question metrics pipeline failed: {result.get('message')}")

            except Exception as error:
                st.error(f"API execution error: {error}")

    st.markdown("### Question Metrics Pipeline Flow")

    st.code(
        """
BigQuery Stack Overflow Questions
        ↓
Tag extraction from posts_questions
        ↓
data/raw/stackoverflow_question_metrics.csv
        ↓
data/processed/stackoverflow_question_metrics_clean.csv
        ↓
PostgreSQL table: stackoverflow_question_metrics
        ↓
FastAPI
        ↓
Streamlit Dashboard
        """,
        language="text"
    )


with tab_history:
    st.markdown("### Pipeline Execution History")

    pipeline_filter = st.selectbox(
        "Filter by pipeline",
        options=[
            "All",
            "stackoverflow_tags_pipeline",
            "stackoverflow_question_metrics_pipeline"
        ]
    )

    params = {"limit": 50}

    if pipeline_filter != "All":
        params["pipeline_name"] = pipeline_filter

    try:
        history_response = api_get("/pipeline/history", params=params)
        history = pd.DataFrame(history_response.get("records", []))

        if history.empty:
            st.info("No execution history found.")
        else:
            st.dataframe(history, width="stretch")

    except Exception as error:
        st.error(f"API connection error: {error}")
