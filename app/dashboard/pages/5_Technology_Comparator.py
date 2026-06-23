import streamlit as st
from app.common.ui import load_global_styles
import plotly.express as px
import pandas as pd
from app.common.api_client import api_get
from app.common.system_settings import get_setting

st.set_page_config(
    page_title="Technology Comparator | StackPulse",
    page_icon="⚖️",
    layout="wide"
)

load_global_styles()

st.title("Technology Comparator")
st.subheader("Compare Stack Overflow technology tags")

st.write(
    """
    This module compares selected technologies through the FastAPI analytics endpoint.
    """
)

try:
    tags_response = api_get(
        "/analytics/available-tags",
        params={"limit": int(get_setting("comparator_tag_limit", "300"))}
    )
    available_tags = tags_response.get("tags", [])
except Exception as error:
    st.error(f"API connection error: {error}")
    st.stop()

default_tags = [
    tag for tag in ["python", "javascript", "java", "sql", "c++", "c#", "php"]
    if tag in available_tags
]

selected_tags = st.multiselect(
    "Select technologies to compare",
    options=available_tags,
    default=default_tags
)

if not selected_tags:
    st.warning("Select at least one technology to compare.")
    st.stop()

params = []
for tag in selected_tags:
    params.append(("tags", tag))

try:
    response = api_get("/analytics/compare", params=params)
    df = pd.DataFrame(response.get("records", []))
except Exception as error:
    st.error(f"API connection error: {error}")
    st.stop()

if df.empty:
    st.warning("No data found for selected technologies.")
    st.stop()

top_row = df.iloc[0]
lowest_row = df.iloc[-1]

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Technologies Compared", len(df))

with col2:
    st.metric("Highest Volume Tag", top_row["tag_name"])

with col3:
    st.metric("Highest Question Count", f"{int(top_row['question_count']):,}")

with col4:
    st.metric("Lowest Question Count", f"{int(lowest_row['question_count']):,}")

st.divider()

st.markdown("### Question Count Comparison")

fig_bar = px.bar(
    df,
    x="tag_name",
    y="question_count",
    text="question_count",
    title="Selected Technologies by Question Count"
)

fig_bar.update_layout(
    xaxis_title="Technology / Tag",
    yaxis_title="Question Count",
    height=520
)

fig_bar.update_traces(
    texttemplate="%{text:,}",
    textposition="outside"
)

st.plotly_chart(fig_bar, width="stretch")

st.divider()

st.markdown("### Share inside loaded dataset")

fig_pie = px.pie(
    df,
    names="tag_name",
    values="question_count",
    title="Relative Share Among Selected Technologies"
)

st.plotly_chart(fig_pie, width="stretch")

st.divider()

st.markdown("### Comparison Table")

st.dataframe(df, width="stretch")

st.divider()

st.markdown("### Interpretation")

leader = str(top_row["tag_name"])
leader_count = int(top_row["question_count"])
last = str(lowest_row["tag_name"])
last_count = int(lowest_row["question_count"])
difference = leader_count - last_count

st.info(
    f"""
    Among the selected technologies, **{leader}** has the highest Stack Overflow volume
    with **{leader_count:,}** questions. The lowest selected technology is **{last}**
    with **{last_count:,}** questions. The difference between both is **{difference:,}**
    questions.
    """
)

