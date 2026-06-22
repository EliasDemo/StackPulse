import streamlit as st

st.set_page_config(
    page_title="StackPulse",
    page_icon="📊",
    layout="wide"
)

st.title("StackPulse")
st.subheader("Focus On Analytics With StackOverflow Data")

st.write(
    """
    Developer Trends Analytics Platform.

    This dashboard will not only show final charts.
    It will also show the full data process:
    ingestion, transformation, data quality, pipeline status, logs and analytics.
    """
)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Pipeline Status", "Pending")

with col2:
    st.metric("Main Source", "Stack Overflow")

with col3:
    st.metric("Project Version", "0.1.0")

with col4:
    st.metric("Mode", "Local")

st.divider()

st.markdown("### System Modules")

st.write(
    """
    - Pipeline Monitor
    - Data Sources
    - Data Quality
    - Data Model
    - Technology Trends
    - Technology Comparator
    - Configuration
    """
)
