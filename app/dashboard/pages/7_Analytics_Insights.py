import streamlit as st
import pandas as pd
from app.common.ui import load_global_styles
from app.common.api_client import api_get

st.set_page_config(
    page_title="Analytics Insights | StackPulse",
    page_icon="🧠",
    layout="wide"
)

load_global_styles()

st.title("Analytics Insights")
st.subheader("Automatic Interpretation Layer")

st.write(
    """
    This module generates automatic insights from the Stack Overflow analytics pipeline.
    It summarizes key findings, operational health and recommended next analytical steps.
    """
)

try:
    response = api_get("/insights/summary")
except Exception as error:
    st.error(f"API connection error: {error}")
    st.stop()

summary = response.get("summary", {})
findings = response.get("findings", [])
recommendations = response.get("recommendations", [])

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Tags Analyzed", f"{summary.get('total_tags', 0):,}")

with col2:
    st.metric("Total Questions", f"{summary.get('total_questions', 0):,}")

with col3:
    st.metric(
        "Average Questions per Tag",
        f"{summary.get('average_questions_per_tag', 0):,.2f}"
    )

st.divider()

st.markdown("### Key Findings")

if not findings:
    st.info("No insights available yet.")
else:
    for item in findings:
        severity = item.get("severity", "info")
        title = item.get("title", "Insight")
        message = item.get("message", "")

        if severity == "success":
            st.success(f"**{title}** — {message}")
        elif severity == "warning":
            st.warning(f"**{title}** — {message}")
        else:
            st.info(f"**{title}** — {message}")

st.divider()

st.markdown("### Recommended Next Steps")

recommendations_df = pd.DataFrame(recommendations)

if recommendations_df.empty:
    st.info("No recommendations available.")
else:
    st.dataframe(recommendations_df, width="stretch")

st.divider()

st.markdown("### Insight Engine Scope")

st.code(
    """
Current Insight Inputs:
- stackoverflow_tags table
- pipeline_runs table
- data_quality_runs table

Current Insight Types:
- leading technology
- gap between top technologies
- top 10 concentration
- pipeline health
- data quality health

Future Insight Types:
- yearly technology growth
- unanswered question ratio
- accepted answer rate
- high-demand low-support technologies
- Stack Overflow vs GitHub comparison
    """,
    language="text"
)
