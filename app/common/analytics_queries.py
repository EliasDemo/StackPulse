import pandas as pd
from app.common.database import engine


def get_top_tags(limit: int = 20) -> pd.DataFrame:
    query = f"""
    SELECT
        tag_name,
        count AS question_count
    FROM stackoverflow_tags
    ORDER BY count DESC
    LIMIT {limit};
    """

    return pd.read_sql(query, engine)


def get_tag_summary() -> dict:
    query = """
    SELECT
        COUNT(*) AS total_tags,
        SUM(count) AS total_questions,
        MAX(count) AS max_questions,
        AVG(count) AS avg_questions
    FROM stackoverflow_tags;
    """

    df = pd.read_sql(query, engine)

    if df.empty:
        return {
            "total_tags": 0,
            "total_questions": 0,
            "max_questions": 0,
            "avg_questions": 0
        }

    row = df.iloc[0]

    return {
        "total_tags": int(row["total_tags"]),
        "total_questions": int(row["total_questions"]),
        "max_questions": int(row["max_questions"]),
        "avg_questions": round(float(row["avg_questions"]), 2)
    }
