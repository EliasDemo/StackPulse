import streamlit as st
from app.common.ui import load_global_styles
import pandas as pd
from app.common.api_client import api_get

st.set_page_config(
    page_title="Data Sources | StackPulse",
    page_icon="🗂️",
    layout="wide"
)

load_global_styles()

st.title("Data Sources")
st.subheader("Source Management and Expansion Roadmap")

st.write(
    """
    This module shows the current and planned data sources for StackPulse through the FastAPI backend.
    The platform starts with Stack Overflow data and is designed to expand into GitHub,
    package registries and job market data.
    """
)

try:
    metrics = api_get("/sources/stackoverflow/metrics")
    sources_response = api_get("/sources/")
except Exception as error:
    st.error(f"API connection error: {error}")
    st.stop()

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Stack Overflow Records Loaded", f"{metrics.get('records_loaded', 0):,}")

with col2:
    st.metric("Last Pipeline Status", metrics.get("last_pipeline_status", "No runs"))

with col3:
    st.metric("Last Quality Status", metrics.get("last_quality_status", "No checks"))

st.divider()

st.markdown("### Source Registry")

sources = pd.DataFrame(sources_response.get("records", []))

if sources.empty:
    st.info("No sources registered.")
else:
    st.dataframe(sources, width="stretch")

st.divider()

st.markdown("### Current Source Architecture")

st.code(
    """
Active Source:
Stack Overflow Public BigQuery Dataset
        ↓
Raw CSV Layer
        ↓
Processed CSV Layer
        ↓
PostgreSQL Analytics Table
        ↓
FastAPI Control Layer
        ↓
Streamlit Dashboard Modules

Future Sources:
GitHub → Repository activity and language usage
PyPI → Python package trends
npm → JavaScript package trends
Job Market → Technology demand signals
    """,
    language="text"
)

st.divider()

st.markdown("### Expansion Plan")

roadmap = pd.DataFrame(
    [
        {
            "phase": "Version 1",
            "source": "Stack Overflow",
            "objective": "Analyze developer technology popularity using tags.",
            "status": "active"
        },
        {
            "phase": "Version 2",
            "source": "GitHub",
            "objective": "Compare Stack Overflow demand with open-source usage.",
            "status": "planned"
        },
        {
            "phase": "Version 3",
            "source": "PyPI / npm",
            "objective": "Analyze package ecosystem trends.",
            "status": "planned"
        },
        {
            "phase": "Version 4",
            "source": "Job Market",
            "objective": "Compare community activity with labor demand.",
            "status": "planned"
        }
    ]
)

st.dataframe(roadmap, width="stretch")

