import streamlit as st
from app.common.ui import load_global_styles
import plotly.express as px
import pandas as pd
from app.common.api_client import api_get
from app.common.system_settings import get_setting

st.set_page_config(
    page_title="Technology Trends | StackPulse",
    page_icon="📈",
    layout="wide"
)

load_global_styles()

st.title("Technology Trends")
st.subheader("Stack Overflow Tags Analytics")

st.write(
    """
    This module consumes analytics data from the StackPulse FastAPI backend.
    """
)

try:
    summary = api_get("/analytics/summary")
except Exception as error:
    st.error(f"API connection error: {error}")
    st.stop()

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Tags Loaded", f"{summary.get('total_tags', 0):,}")

with col2:
    st.metric("Total Questions", f"{summary.get('total_questions', 0):,}")

with col3:
    st.metric("Top Tag Questions", f"{summary.get('max_questions', 0):,}")

with col4:
    st.metric("Average Questions per Tag", f"{summary.get('avg_questions', 0):,.2f}")

st.divider()

limit = st.slider(
    "Number of tags to display",
    min_value=5,
    max_value=100,
    value=int(get_setting("top_tags_display_limit", "20")),
    step=5
)

try:
    response = api_get("/analytics/top-tags", params={"limit": limit})
    df = pd.DataFrame(response.get("records", []))
except Exception as error:
    st.error(f"API connection error: {error}")
    st.stop()

st.markdown("### Top Stack Overflow Tags")

if df.empty:
    st.warning("No data available.")
    st.stop()

fig = px.bar(
    df,
    x="tag_name",
    y="question_count",
    text="question_count",
    title=f"Top {limit} Stack Overflow Tags by Question Count"
)

fig.update_layout(
    xaxis_title="Technology / Tag",
    yaxis_title="Question Count",
    height=550
)

fig.update_traces(texttemplate="%{text:,}", textposition="outside")

st.plotly_chart(fig, width="stretch")

st.markdown("### Data Table")
st.dataframe(df, width="stretch")

