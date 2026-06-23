import streamlit as st
import pandas as pd
import plotly.express as px
from app.common.ui import load_global_styles
from app.common.api_client import api_get, api_post

st.set_page_config(
    page_title="Question Metrics | StackPulse",
    page_icon="📌",
    layout="wide"
)

load_global_styles()

st.title("Question Metrics")
st.subheader("Question-Level Analytics by Technology and Year")

st.write(
    """
    This module analyzes Stack Overflow question-level metrics aggregated by technology tag and year.
    It includes question volume, answer rate, accepted answer rate, average views and average score.
    """
)

st.markdown("### Pipeline Control")

start_year = st.slider(
    "Start year",
    min_value=2015,
    max_value=2025,
    value=2020,
    step=1
)

if st.button("Run Question Metrics Pipeline", type="primary"):
    with st.spinner("Running question metrics pipeline through FastAPI..."):
        try:
            result = api_post("/question-metrics/run", params={"start_year": start_year})

            if result.get("status") == "success":
                st.success(
                    f"Question metrics pipeline completed. Records processed: {result.get('records_processed', 0):,}"
                )
            else:
                st.error(f"Pipeline failed: {result.get('message')}")

        except Exception as error:
            st.error(f"API execution error: {error}")

st.divider()

try:
    summary = api_get("/question-metrics/summary")
    latest_response = api_get("/question-metrics/latest")
    by_year_response = api_get("/question-metrics/by-year")
except Exception as error:
    st.error(f"API connection error: {error}")
    st.stop()

latest_df = pd.DataFrame(latest_response.get("records", []))
year_df = pd.DataFrame(by_year_response.get("records", []))

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Metric Records", f"{summary.get('total_records', 0):,}")

with col2:
    st.metric("Total Questions", f"{summary.get('total_questions', 0):,}")

with col3:
    st.metric("Average Answer Rate", f"{summary.get('avg_answer_rate', 0):.2f}%")

col4, col5, col6 = st.columns(3)

with col4:
    st.metric("Average Accepted Answer Rate", f"{summary.get('avg_accepted_answer_rate', 0):.2f}%")

with col5:
    st.metric("Average Views", f"{summary.get('avg_views', 0):,.2f}")

with col6:
    st.metric("Average Score", f"{summary.get('avg_score', 0):,.2f}")

st.divider()

if latest_df.empty or year_df.empty:
    st.warning("No question metrics available. Run the pipeline first.")
    st.stop()

st.markdown("### Latest Year Technology Difficulty")

fig_answer_rate = px.bar(
    latest_df.sort_values("answer_rate", ascending=True),
    x="tag_name",
    y="answer_rate",
    text="answer_rate",
    title="Answer Rate by Technology Tag"
)

fig_answer_rate.update_layout(
    xaxis_title="Technology / Tag",
    yaxis_title="Answer Rate (%)",
    height=520
)

fig_answer_rate.update_traces(texttemplate="%{text:.2f}%", textposition="outside")

st.plotly_chart(fig_answer_rate, width="stretch")

st.divider()

st.markdown("### Questions Over Time")

selected_tags = st.multiselect(
    "Select tags for time trend",
    options=sorted(year_df["tag_name"].unique().tolist()),
    default=["javascript", "python", "java", "sql"]
)

filtered_year_df = year_df[year_df["tag_name"].isin(selected_tags)]

fig_trend = px.line(
    filtered_year_df,
    x="year",
    y="questions",
    color="tag_name",
    markers=True,
    title="Question Volume Trend by Technology"
)

fig_trend.update_layout(
    xaxis_title="Year",
    yaxis_title="Questions",
    height=520
)

st.plotly_chart(fig_trend, width="stretch")

st.divider()

st.markdown("### Latest Metrics Table")
st.dataframe(latest_df, width="stretch")
