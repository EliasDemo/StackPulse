import pandas as pd
from app.common.database import engine


def get_question_metrics_summary() -> dict:
    query = """
    SELECT
        COUNT(*) AS total_records,
        SUM(questions) AS total_questions,
        ROUND(AVG(answer_rate)::numeric, 2) AS avg_answer_rate,
        ROUND(AVG(accepted_answer_rate)::numeric, 2) AS avg_accepted_answer_rate,
        ROUND(AVG(avg_views)::numeric, 2) AS avg_views,
        ROUND(AVG(avg_score)::numeric, 2) AS avg_score
    FROM stackoverflow_question_metrics;
    """

    df = pd.read_sql(query, engine)

    if df.empty:
        return {
            "total_records": 0,
            "total_questions": 0,
            "avg_answer_rate": 0,
            "avg_accepted_answer_rate": 0,
            "avg_views": 0,
            "avg_score": 0
        }

    row = df.iloc[0]

    return {
        "total_records": int(row["total_records"]),
        "total_questions": int(row["total_questions"]),
        "avg_answer_rate": float(row["avg_answer_rate"]),
        "avg_accepted_answer_rate": float(row["avg_accepted_answer_rate"]),
        "avg_views": float(row["avg_views"]),
        "avg_score": float(row["avg_score"])
    }


def get_question_metrics_by_year() -> pd.DataFrame:
    query = """
    SELECT
        year,
        tag_name,
        questions,
        answered_questions,
        accepted_answer_questions,
        unanswered_questions,
        answer_rate,
        accepted_answer_rate,
        avg_views,
        avg_score
    FROM stackoverflow_question_metrics
    ORDER BY
        year,
        questions DESC;
    """

    return pd.read_sql(query, engine)


def get_latest_question_metrics() -> pd.DataFrame:
    query = """
    WITH latest_year AS (
        SELECT MAX(year) AS year
        FROM stackoverflow_question_metrics
    )
    SELECT
        qm.tag_name,
        qm.year,
        qm.questions,
        qm.unanswered_questions,
        qm.answer_rate,
        qm.accepted_answer_rate,
        qm.avg_views,
        qm.avg_score
    FROM stackoverflow_question_metrics qm
    INNER JOIN latest_year ly
        ON qm.year = ly.year
    ORDER BY qm.questions DESC;
    """

    return pd.read_sql(query, engine)
