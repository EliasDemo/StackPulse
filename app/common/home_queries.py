import pandas as pd
from app.common.database import engine


def get_home_summary() -> dict:
    summary = {
        "pipeline_last_status": "No runs",
        "pipeline_total_runs": 0,
        "last_records_processed": 0,
        "top_tag": "N/A",
        "top_tag_count": 0,
        "total_tags_loaded": 0,
        "last_quality_status": "No checks"
    }

    try:
        df_runs = pd.read_sql(
            """
            SELECT
                status,
                started_at,
                records_processed
            FROM pipeline_runs
            ORDER BY started_at DESC
            LIMIT 1;
            """,
            engine
        )

        if not df_runs.empty:
            summary["pipeline_last_status"] = str(df_runs.iloc[0]["status"])
            summary["last_records_processed"] = int(df_runs.iloc[0]["records_processed"])
    except Exception:
        pass

    try:
        df_total_runs = pd.read_sql(
            "SELECT COUNT(*) AS total_runs FROM pipeline_runs;",
            engine
        )

        if not df_total_runs.empty:
            summary["pipeline_total_runs"] = int(df_total_runs.iloc[0]["total_runs"])
    except Exception:
        pass

    try:
        df_tags = pd.read_sql(
            """
            SELECT
                COUNT(*) AS total_tags
            FROM stackoverflow_tags;
            """,
            engine
        )

        if not df_tags.empty:
            summary["total_tags_loaded"] = int(df_tags.iloc[0]["total_tags"])
    except Exception:
        pass

    try:
        df_top_tag = pd.read_sql(
            """
            SELECT
                tag_name,
                count
            FROM stackoverflow_tags
            ORDER BY count DESC
            LIMIT 1;
            """,
            engine
        )

        if not df_top_tag.empty:
            summary["top_tag"] = str(df_top_tag.iloc[0]["tag_name"])
            summary["top_tag_count"] = int(df_top_tag.iloc[0]["count"])
    except Exception:
        pass

    try:
        df_quality = pd.read_sql(
            """
            SELECT
                status
            FROM data_quality_runs
            ORDER BY checked_at DESC
            LIMIT 1;
            """,
            engine
        )

        if not df_quality.empty:
            if str(df_quality.iloc[0]["status"]).lower() == "passed":
                summary["last_quality_status"] = "Passed"
            else:
                summary["last_quality_status"] = "Failed"
    except Exception:
        pass

    return summary
