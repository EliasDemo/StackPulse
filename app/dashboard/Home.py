import streamlit as st
from app.common.ui import load_global_styles
from app.common.api_client import api_get

st.set_page_config(
    page_title="StackPulse",
    page_icon="📊",
    layout="wide"
)

load_global_styles()

st.title("StackPulse")
st.subheader("Focus On Analytics With StackOverflow Data")

st.markdown(
    """
    <p class="muted-text">
    Developer Trends Analytics Platform powered by BigQuery, PostgreSQL, FastAPI and Streamlit.
    This dashboard monitors the complete data lifecycle: extraction, transformation,
    data quality, pipeline execution and analytics.
    </p>
    """,
    unsafe_allow_html=True
)

try:
    pipeline_status = api_get("/pipeline/status")
    quality_history = api_get("/quality/history", params={"limit": 1})
    analytics_summary = api_get("/analytics/summary")
    top_tags = api_get("/analytics/top-tags", params={"limit": 1})
    pipeline_history = api_get("/pipeline/history", params={"limit": 100})

    last_pipeline_status = pipeline_status.get("status", "No runs")

    quality_records = quality_history.get("records", [])
    last_quality_status = quality_records[0].get("status", "No checks") if quality_records else "No checks"

    total_tags_loaded = analytics_summary.get("total_tags", 0)

    top_tag_records = top_tags.get("records", [])
    top_tag = top_tag_records[0].get("tag_name", "N/A") if top_tag_records else "N/A"
    top_tag_questions = top_tag_records[0].get("question_count", 0) if top_tag_records else 0

    last_run = pipeline_status.get("last_run")
    last_records_processed = last_run.get("records_processed", 0) if last_run else 0

    pipeline_runs = len(pipeline_history.get("records", []))

except Exception as error:
    st.error(f"API connection error: {error}")
    st.stop()

st.divider()

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Pipeline Status", last_pipeline_status)

with col2:
    st.metric("Quality Status", last_quality_status)

with col3:
    st.metric("Tags Loaded", f"{total_tags_loaded:,}")

with col4:
    st.metric("Pipeline Runs", f"{pipeline_runs:,}")

col5, col6, col7 = st.columns(3)

with col5:
    st.metric("Last Records Processed", f"{last_records_processed:,}")

with col6:
    st.metric("Top Tag", top_tag)

with col7:
    st.metric("Top Tag Questions", f"{top_tag_questions:,}")

st.divider()

st.markdown("### System Modules")

st.markdown(
    """
    <div class="section-card">
    <b>Pipeline Monitor</b> → Execute and monitor the Stack Overflow pipeline through FastAPI<br>
    <b>Data Sources</b> → Manage active and future data sources<br>
    <b>Data Quality</b> → Validate raw, processed and PostgreSQL consistency<br>
    <b>Technology Trends</b> → Analyze tag popularity and question volume<br>
    <b>Technology Comparator</b> → Compare selected technologies interactively<br>
    <b>Configuration</b> → Manage operational settings persisted in PostgreSQL<br><b>Analytics Insights</b> → Generate automatic findings and recommendations
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown("### Current Architecture")

st.code(
    """
BigQuery Public Dataset
        ↓
Raw Layer
        ↓
Processed Layer
        ↓
PostgreSQL
        ↓
FastAPI Control Layer
        ↓
Streamlit Dashboard
    """,
    language="text"
)
