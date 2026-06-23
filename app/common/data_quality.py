from pathlib import Path
from datetime import datetime
import pandas as pd
from sqlalchemy import text
from app.common.database import engine

RAW_FILE = Path("data/raw/stackoverflow_tags.csv")
PROCESSED_FILE = Path("data/processed/stackoverflow_tags_clean.csv")
TABLE_NAME = "stackoverflow_tags"


def initialize_data_quality_table() -> None:
    query = """
    CREATE TABLE IF NOT EXISTS data_quality_runs (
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
    initialize_data_quality_table()

    query = text("""
    INSERT INTO data_quality_runs (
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


def run_data_quality_checks() -> pd.DataFrame:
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
        add_result("raw_file_exists", "failed", f"File not found: {RAW_FILE}")
    else:
        add_result("raw_file_exists", "passed", f"File found: {RAW_FILE}")

    if not PROCESSED_FILE.exists():
        add_result("processed_file_exists", "failed", f"File not found: {PROCESSED_FILE}")
        return pd.DataFrame(results)

    add_result("processed_file_exists", "passed", f"File found: {PROCESSED_FILE}")

    df = pd.read_csv(PROCESSED_FILE)

    if df.empty:
        add_result("processed_file_not_empty", "failed", "Processed CSV has 0 rows.")
        return pd.DataFrame(results)

    add_result("processed_file_not_empty", "passed", f"Processed CSV has {len(df)} rows.")

    required_columns = ["id", "tag_name", "count", "excerpt_post_id", "wiki_post_id"]
    missing_columns = [col for col in required_columns if col not in df.columns]

    if missing_columns:
        add_result("required_columns_exist", "failed", f"Missing columns: {missing_columns}")
    else:
        add_result("required_columns_exist", "passed", "All required columns exist.")

    null_tag_names = int(df["tag_name"].isna().sum())

    if null_tag_names > 0:
        add_result("tag_name_not_null", "failed", f"Null tag_name values: {null_tag_names}")
    else:
        add_result("tag_name_not_null", "passed", "No null tag_name values.")

    null_counts = int(df["count"].isna().sum())

    if null_counts > 0:
        add_result("count_not_null", "failed", f"Null count values: {null_counts}")
    else:
        add_result("count_not_null", "passed", "No null count values.")

    negative_counts = int((df["count"] < 0).sum())

    if negative_counts > 0:
        add_result("count_non_negative", "failed", f"Negative count values: {negative_counts}")
    else:
        add_result("count_non_negative", "passed", "No negative count values.")

    duplicated_tags = int(df["tag_name"].duplicated().sum())

    if duplicated_tags > 0:
        add_result("tag_name_unique", "failed", f"Duplicated tag_name values: {duplicated_tags}")
    else:
        add_result("tag_name_unique", "passed", "All tag_name values are unique.")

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


def get_quality_history(limit: int = 50) -> pd.DataFrame:
    initialize_data_quality_table()

    query = f"""
    SELECT
        id,
        check_name,
        status,
        details,
        checked_at
    FROM data_quality_runs
    ORDER BY checked_at DESC
    LIMIT {limit};
    """

    return pd.read_sql(query, engine)
