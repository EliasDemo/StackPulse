from pathlib import Path
from datetime import datetime
import pandas as pd
from sqlalchemy import text
from app.common.database import engine

RAW_FILE = Path("data/raw/stackoverflow_question_metrics.csv")
PROCESSED_FILE = Path("data/processed/stackoverflow_question_metrics_clean.csv")
TABLE_NAME = "stackoverflow_question_metrics"


def initialize_question_metrics_quality_table() -> None:
    query = """
    CREATE TABLE IF NOT EXISTS question_metrics_quality_runs (
        id SERIAL PRIMARY KEY,
        check_name VARCHAR(150) NOT NULL,
        status VARCHAR(50) NOT NULL,
        details TEXT NULL,
        checked_at TIMESTAMP NOT NULL
    );
    """

    with engine.begin() as connection:
        connection.execute(text(query))


def save_quality_result(check_name: str, status: str, details: str) -> None:
    initialize_question_metrics_quality_table()

    query = text("""
    INSERT INTO question_metrics_quality_runs (
        check_name,
        status,
        details,
        checked_at
    )
    VALUES (
        :check_name,
        :status,
        :details,
        :checked_at
    );
    """)

    with engine.begin() as connection:
        connection.execute(
            query,
            {
                "check_name": check_name,
                "status": status,
                "details": details,
                "checked_at": datetime.now()
            }
        )


def run_question_metrics_quality_checks() -> pd.DataFrame:
    results = []

    def add_result(check_name: str, status: str, details: str) -> None:
        results.append(
            {
                "check_name": check_name,
                "status": status,
                "details": details
            }
        )
        save_quality_result(check_name, status, details)

    if not RAW_FILE.exists():
        add_result("raw_question_metrics_file_exists", "failed", f"File not found: {RAW_FILE}")
    else:
        add_result("raw_question_metrics_file_exists", "passed", f"File found: {RAW_FILE}")

    if not PROCESSED_FILE.exists():
        add_result("processed_question_metrics_file_exists", "failed", f"File not found: {PROCESSED_FILE}")
        return pd.DataFrame(results)

    add_result("processed_question_metrics_file_exists", "passed", f"File found: {PROCESSED_FILE}")

    df = pd.read_csv(PROCESSED_FILE)

    if df.empty:
        add_result("processed_question_metrics_not_empty", "failed", "Processed question metrics file has 0 rows.")
        return pd.DataFrame(results)

    add_result("processed_question_metrics_not_empty", "passed", f"Processed file has {len(df)} rows.")

    required_columns = [
        "year",
        "tag_name",
        "questions",
        "answered_questions",
        "accepted_answer_questions",
        "unanswered_questions",
        "answer_rate",
        "accepted_answer_rate",
        "avg_views",
        "avg_score"
    ]

    missing_columns = [col for col in required_columns if col not in df.columns]

    if missing_columns:
        add_result("required_columns_exist", "failed", f"Missing columns: {missing_columns}")
        return pd.DataFrame(results)

    add_result("required_columns_exist", "passed", "All required columns exist.")

    if df["year"].isna().sum() > 0:
        add_result("year_not_null", "failed", f"Null year values: {int(df['year'].isna().sum())}")
    else:
        add_result("year_not_null", "passed", "No null year values.")

    if df["tag_name"].isna().sum() > 0:
        add_result("tag_name_not_null", "failed", f"Null tag_name values: {int(df['tag_name'].isna().sum())}")
    else:
        add_result("tag_name_not_null", "passed", "No null tag_name values.")

    duplicated_keys = int(df[["year", "tag_name"]].duplicated().sum())

    if duplicated_keys > 0:
        add_result("year_tag_unique", "failed", f"Duplicated year/tag rows: {duplicated_keys}")
    else:
        add_result("year_tag_unique", "passed", "All year/tag combinations are unique.")

    negative_questions = int((df["questions"] < 0).sum())

    if negative_questions > 0:
        add_result("questions_non_negative", "failed", f"Negative questions values: {negative_questions}")
    else:
        add_result("questions_non_negative", "passed", "No negative questions values.")

    invalid_answer_rate = int(((df["answer_rate"] < 0) | (df["answer_rate"] > 100)).sum())

    if invalid_answer_rate > 0:
        add_result("answer_rate_between_0_and_100", "failed", f"Invalid answer_rate values: {invalid_answer_rate}")
    else:
        add_result("answer_rate_between_0_and_100", "passed", "All answer_rate values are between 0 and 100.")

    invalid_accepted_rate = int(((df["accepted_answer_rate"] < 0) | (df["accepted_answer_rate"] > 100)).sum())

    if invalid_accepted_rate > 0:
        add_result("accepted_answer_rate_between_0_and_100", "failed", f"Invalid accepted_answer_rate values: {invalid_accepted_rate}")
    else:
        add_result("accepted_answer_rate_between_0_and_100", "passed", "All accepted_answer_rate values are between 0 and 100.")

    inconsistent_counts = int(
        (
            df["questions"]
            != df["answered_questions"] + df["unanswered_questions"]
        ).sum()
    )

    if inconsistent_counts > 0:
        add_result("answered_plus_unanswered_equals_questions", "failed", f"Inconsistent rows: {inconsistent_counts}")
    else:
        add_result("answered_plus_unanswered_equals_questions", "passed", "Answered + unanswered equals questions.")

    try:
        postgres_count = pd.read_sql(
            f"SELECT COUNT(*) AS total FROM {TABLE_NAME};",
            engine
        ).iloc[0]["total"]

        if int(postgres_count) == len(df):
            add_result(
                "processed_postgres_row_count_match",
                "passed",
                f"Processed rows: {len(df)} | PostgreSQL rows: {int(postgres_count)}"
            )
        else:
            add_result(
                "processed_postgres_row_count_match",
                "failed",
                f"Processed rows: {len(df)} | PostgreSQL rows: {int(postgres_count)}"
            )

    except Exception as error:
        add_result("postgres_table_available", "failed", str(error))

    return pd.DataFrame(results)


def get_question_metrics_quality_history(limit: int = 50) -> pd.DataFrame:
    initialize_question_metrics_quality_table()

    query = f"""
    SELECT
        id,
        check_name,
        status,
        details,
        checked_at
    FROM question_metrics_quality_runs
    ORDER BY checked_at DESC
    LIMIT {limit};
    """

    return pd.read_sql(query, engine)
