import streamlit as st


def load_global_styles() -> None:
    st.markdown(
        """
        <style>
        .block-container {
            padding-top: 3rem;
            padding-bottom: 3rem;
            max-width: 1180px;
        }

        h1 {
            font-size: 2.8rem !important;
            font-weight: 800 !important;
            letter-spacing: -0.04em;
            color: #1F2937;
        }

        h2, h3 {
            color: #1F2937;
            font-weight: 750 !important;
        }

        div[data-testid="stMetric"] {
            background: #FFFFFF;
            border: 1px solid #E5E7EB;
            padding: 1.1rem 1.2rem;
            border-radius: 16px;
            box-shadow: 0 4px 14px rgba(15, 23, 42, 0.05);
        }

        div[data-testid="stMetricLabel"] {
            font-size: 0.88rem;
            color: #6B7280;
        }

        div[data-testid="stMetricValue"] {
            font-size: 2rem;
            font-weight: 750;
            color: #111827;
        }

        section[data-testid="stSidebar"] {
            background-color: #F3F6FA;
            border-right: 1px solid #E5E7EB;
        }

        section[data-testid="stSidebar"] a {
            border-radius: 10px;
            padding: 0.35rem 0.55rem;
        }

        .stButton > button {
            border-radius: 10px;
            font-weight: 700;
            padding: 0.65rem 1.1rem;
        }

        div[data-testid="stDataFrame"] {
            border-radius: 14px;
            overflow: hidden;
            border: 1px solid #E5E7EB;
        }

        div[data-testid="stAlert"] {
            border-radius: 14px;
        }

        .section-card {
            background: #FFFFFF;
            border: 1px solid #E5E7EB;
            border-radius: 18px;
            padding: 1.25rem 1.4rem;
            box-shadow: 0 4px 16px rgba(15, 23, 42, 0.04);
            margin-bottom: 1rem;
        }

        .muted-text {
            color: #6B7280;
            font-size: 0.98rem;
        }

        .architecture-box {
            background: #F8FAFC;
            border: 1px solid #E5E7EB;
            border-radius: 16px;
            padding: 1rem;
        }
        </style>
        """,
        unsafe_allow_html=True
    )


def page_header(title: str, subtitle: str, description: str) -> None:
    st.title(title)
    st.subheader(subtitle)
    st.markdown(f'<p class="muted-text">{description}</p>', unsafe_allow_html=True)
    st.divider()


def status_badge(label: str, status: str) -> None:
    normalized = str(status).lower()

    if normalized in ["success", "passed", "active", "ok"]:
        color = "#DCFCE7"
        text = "#166534"
    elif normalized in ["failed", "error"]:
        color = "#FEE2E2"
        text = "#991B1B"
    else:
        color = "#FEF3C7"
        text = "#92400E"

    st.markdown(
        f"""
        <div style="
            display:inline-block;
            background:{color};
            color:{text};
            padding:0.35rem 0.7rem;
            border-radius:999px;
            font-weight:700;
            font-size:0.85rem;
        ">
            {label}: {status}
        </div>
        """,
        unsafe_allow_html=True
    )
