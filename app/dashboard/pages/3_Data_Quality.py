import streamlit as st
import pandas as pd
from app.common.ui import load_global_styles
from app.common.api_client import api_get, api_post

st.set_page_config(
    page_title="Data Quality | StackPulse",
    page_icon="✅",
    layout="wide"
)

load_global_styles()

st.title("Data Quality")
st.subheader("Validation Layer")

st.write(
    """
    This module validates the quality of StackPulse analytical datasets through the FastAPI backend.
    It checks raw files, processed files, required columns, null values, duplicated keys,
    invalid metrics and PostgreSQL consistency.
    """
)

tab_tags, tab_question_metrics = st.tabs(
    [
        "Stack Overflow Tags",
        "Question Metrics"
    ]
)

with tab_tags:
    st.markdown("### Stack Overflow Tags Quality")

    if st.button("Run Tags Quality Checks", type="primary"):
        with st.spinner("Running tags quality checks through FastAPI..."):
            try:
                response = api_post("/quality/run")
            except Exception as error:
                st.error(f"API quality execution failed: {error}")
                st.stop()

        checks_executed = response.get("checks_executed", 0)
        passed = response.get("passed", 0)
        failed = response.get("failed", 0)
        results = pd.DataFrame(response.get("records", []))

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("Checks Executed", checks_executed)

        with col2:
            st.metric("Passed", passed)

        with col3:
            st.metric("Failed", failed)

        if failed == 0:
            st.success("All tags data quality checks passed.")
        else:
            st.error("Some tags data quality checks failed.")

        st.markdown("### Current Tags Check Results")
        st.dataframe(results, width="stretch")

    st.markdown("### Tags Quality History")

    try:
        history_response = api_get("/quality/history", params={"limit": 50})
        history = pd.DataFrame(history_response.get("records", []))

        if history.empty:
            st.info("No tags quality history found yet.")
        else:
            st.dataframe(history, width="stretch")

    except Exception as error:
        st.error(f"API connection error: {error}")


with tab_question_metrics:
    st.markdown("### Question Metrics Quality")

    if st.button("Run Question Metrics Quality Checks", type="primary"):
        with st.spinner("Running question metrics quality checks through FastAPI..."):
            try:
                response = api_post("/quality/question-metrics/run")
            except Exception as error:
                st.error(f"API quality execution failed: {error}")
                st.stop()

        checks_executed = response.get("checks_executed", 0)
        passed = response.get("passed", 0)
        failed = response.get("failed", 0)
        results = pd.DataFrame(response.get("records", []))

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("Checks Executed", checks_executed)

        with col2:
            st.metric("Passed", passed)

        with col3:
            st.metric("Failed", failed)

        if failed == 0:
            st.success("All question metrics data quality checks passed.")
        else:
            st.error("Some question metrics data quality checks failed.")

        st.markdown("### Current Question Metrics Check Results")
        st.dataframe(results, width="stretch")

    st.markdown("### Question Metrics Quality Rules")

    rules = pd.DataFrame(
        [
            {"rule": "raw_question_metrics_file_exists", "description": "The raw question metrics CSV must exist."},
            {"rule": "processed_question_metrics_file_exists", "description": "The processed question metrics CSV must exist."},
            {"rule": "processed_question_metrics_not_empty", "description": "The processed file must contain records."},
            {"rule": "required_columns_exist", "description": "Required columns must be present."},
            {"rule": "year_not_null", "description": "Year must not be null."},
            {"rule": "tag_name_not_null", "description": "Tag name must not be null."},
            {"rule": "year_tag_unique", "description": "Each year/tag combination must be unique."},
            {"rule": "questions_non_negative", "description": "Questions must not be negative."},
            {"rule": "answer_rate_between_0_and_100", "description": "Answer rate must be between 0 and 100."},
            {"rule": "accepted_answer_rate_between_0_and_100", "description": "Accepted answer rate must be between 0 and 100."},
            {"rule": "answered_plus_unanswered_equals_questions", "description": "Answered plus unanswered must equal total questions."},
            {"rule": "processed_postgres_row_count_match", "description": "Processed rows and PostgreSQL rows must match."},
        ]
    )

    st.dataframe(rules, width="stretch")

    st.markdown("### Question Metrics Quality History")

    try:
        history_response = api_get("/quality/question-metrics/history", params={"limit": 50})
        history = pd.DataFrame(history_response.get("records", []))

        if history.empty:
            st.info("No question metrics quality history found yet.")
        else:
            st.dataframe(history, width="stretch")

    except Exception as error:
        st.error(f"API connection error: {error}")
