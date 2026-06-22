import streamlit as st
import plotly.express as px
from app.common.analytics_queries import get_top_tags, get_tag_summary

st.set_page_config(
    page_title="Technology Trends | StackPulse",
    page_icon="📈",
    layout="wide"
)

st.title("Technology Trends")
st.subheader("Stack Overflow Tags Analytics")

st.write(
    """
    This module analyzes the most used technologies in Stack Overflow based on public BigQuery data.
    The data was extracted, stored locally and loaded into PostgreSQL.
    """
)

summary = get_tag_summary()

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Tags Loaded", f"{summary['total_tags']:,}")

with col2:
    st.metric("Total Questions", f"{summary['total_questions']:,}")

with col3:
    st.metric("Top Tag Questions", f"{summary['max_questions']:,}")

with col4:
    st.metric("Average Questions per Tag", f"{summary['avg_questions']:,.2f}")

st.divider()

limit = st.slider("Number of tags to display", min_value=5, max_value=50, value=20, step=5)

df = get_top_tags(limit)

st.markdown("### Top Stack Overflow Tags")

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

st.plotly_chart(fig, use_container_width=True)

st.markdown("### Data Table")
st.dataframe(df, use_container_width=True)
