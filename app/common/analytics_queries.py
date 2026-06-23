import pandas as pd
from sqlalchemy import text, bindparam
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


def get_available_tags(limit: int = 300) -> list[str]:
    query = f"""
    SELECT
        tag_name
    FROM stackoverflow_tags
    ORDER BY count DESC
    LIMIT {limit};
    """

    df = pd.read_sql(query, engine)

    return df["tag_name"].tolist()


def get_tags_for_comparison(selected_tags: list[str]) -> pd.DataFrame:
    if not selected_tags:
        return pd.DataFrame(
            columns=[
                "tag_name",
                "question_count",
                "rank",
                "share_percent"
            ]
        )

    query = text(
        """
        SELECT
            tag_name,
            count AS question_count,
            RANK() OVER (ORDER BY count DESC) AS rank
        FROM stackoverflow_tags
        WHERE tag_name IN :tags
        ORDER BY count DESC;
        """
    ).bindparams(bindparam("tags", expanding=True))

    df = pd.read_sql(query, engine, params={"tags": selected_tags})

    total_query = """
    SELECT
        SUM(count) AS total_questions
    FROM stackoverflow_tags;
    """

    total_df = pd.read_sql(total_query, engine)
    total_questions = int(total_df.iloc[0]["total_questions"])

    df["share_percent"] = round((df["question_count"] / total_questions) * 100, 4)

    return df
