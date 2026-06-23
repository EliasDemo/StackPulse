import streamlit as st
from app.common.ui import load_global_styles
import pandas as pd
from app.common.api_client import api_get, api_put

st.set_page_config(
    page_title="Configuration | StackPulse",
    page_icon="⚙️",
    layout="wide"
)

load_global_styles()

st.title("System Configuration")
st.subheader("Operational Settings")

st.write(
    """
    This module stores configurable parameters for StackPulse through the FastAPI backend.
    These settings make the dashboard operational and adaptable instead of static.
    """
)


def get_setting_value(settings_df: pd.DataFrame, key: str, default: str) -> str:
    if settings_df.empty:
        return default

    row = settings_df[settings_df["setting_key"] == key]

    if row.empty:
        return default

    return str(row.iloc[0]["setting_value"])


try:
    settings_response = api_get("/settings/")
    settings = pd.DataFrame(settings_response.get("records", []))
except Exception as error:
    st.error(f"API connection error: {error}")
    st.stop()

st.markdown("### Editable Settings")

current_default_extract_limit = int(get_setting_value(settings, "default_extract_limit", "1000"))
current_top_tags_display_limit = int(get_setting_value(settings, "top_tags_display_limit", "20"))
current_comparator_tag_limit = int(get_setting_value(settings, "comparator_tag_limit", "300"))
current_project_mode = get_setting_value(settings, "project_mode", "local")
current_active_source = get_setting_value(settings, "active_source", "Stack Overflow")

col1, col2 = st.columns(2)

with col1:
    default_extract_limit = st.number_input(
        "Default extract limit",
        min_value=100,
        max_value=10000,
        value=current_default_extract_limit,
        step=100
    )

    top_tags_display_limit = st.number_input(
        "Top tags display limit",
        min_value=5,
        max_value=100,
        value=current_top_tags_display_limit,
        step=5
    )

    comparator_tag_limit = st.number_input(
        "Comparator available tag limit",
        min_value=50,
        max_value=1000,
        value=current_comparator_tag_limit,
        step=50
    )

with col2:
    project_modes = ["local", "development", "production"]

    project_mode = st.selectbox(
        "Project mode",
        options=project_modes,
        index=project_modes.index(current_project_mode)
        if current_project_mode in project_modes
        else 0
    )

    active_sources = ["Stack Overflow", "GitHub", "PyPI", "npm", "Job Market"]

    active_source = st.selectbox(
        "Active source",
        options=active_sources,
        index=active_sources.index(current_active_source)
        if current_active_source in active_sources
        else 0
    )

if st.button("Save Configuration", type="primary"):
    try:
        api_put(
            "/settings/default_extract_limit",
            json={"setting_value": str(default_extract_limit)}
        )
        api_put(
            "/settings/top_tags_display_limit",
            json={"setting_value": str(top_tags_display_limit)}
        )
        api_put(
            "/settings/comparator_tag_limit",
            json={"setting_value": str(comparator_tag_limit)}
        )
        api_put(
            "/settings/project_mode",
            json={"setting_value": project_mode}
        )
        api_put(
            "/settings/active_source",
            json={"setting_value": active_source}
        )

        st.success("Configuration saved successfully through FastAPI.")

    except Exception as error:
        st.error(f"API configuration update failed: {error}")

st.divider()

st.markdown("### Current System Settings")

try:
    refreshed_settings = pd.DataFrame(api_get("/settings/").get("records", []))
    st.dataframe(refreshed_settings, width="stretch")
except Exception:
    st.dataframe(settings, width="stretch")

st.divider()

st.markdown("### Configuration Impact")

st.code(
    """
default_extract_limit      → Used by Pipeline Monitor as the default extraction size
top_tags_display_limit     → Used by Technology Trends as the default chart size
comparator_tag_limit       → Used by Technology Comparator to load available tags
project_mode               → Identifies local/development/production execution
active_source              → Defines the current main data source
    """,
    language="text"
)

