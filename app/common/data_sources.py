from datetime import datetime
import pandas as pd
from sqlalchemy import text
from app.common.database import engine


def initialize_data_sources_table() -> None:
    query = """
    CREATE TABLE IF NOT EXISTS data_sources (
        id SERIAL PRIMARY KEY,
        source_name VARCHAR(150) NOT NULL UNIQUE,
        source_type VARCHAR(100) NOT NULL,
        status VARCHAR(50) NOT NULL,
        layer_status VARCHAR(100) NOT NULL,
        connection_method VARCHAR(150) NOT NULL,
        description TEXT NULL,
        updated_at TIMESTAMP NOT NULL
    );
    """

    with engine.begin() as connection:
        connection.execute(text(query))


def seed_data_sources() -> None:
    initialize_data_sources_table()

    sources = [
        {
            "source_name": "Stack Overflow",
            "source_type": "Public BigQuery Dataset",
            "status": "active",
            "layer_status": "raw + processed + postgres",
            "connection_method": "Google BigQuery",
            "description": "Main active source for developer technology analytics."
        },
        {
            "source_name": "GitHub",
            "source_type": "Public Dataset / API",
            "status": "planned",
            "layer_status": "not implemented",
            "connection_method": "Future BigQuery or GitHub API",
            "description": "Future source for repository, language and open-source activity analysis."
        },
        {
            "source_name": "PyPI",
            "source_type": "Package Registry",
            "status": "planned",
            "layer_status": "not implemented",
            "connection_method": "Future API extraction",
            "description": "Future source for Python package trends."
        },
        {
            "source_name": "npm",
            "source_type": "Package Registry",
            "status": "planned",
            "layer_status": "not implemented",
            "connection_method": "Future API extraction",
            "description": "Future source for JavaScript ecosystem trends."
        },
        {
            "source_name": "Job Market",
            "source_type": "External Dataset / API",
            "status": "planned",
            "layer_status": "not implemented",
            "connection_method": "Future API or CSV ingestion",
            "description": "Future source for comparing developer demand with Stack Overflow activity."
        }
    ]

    query = text("""
    INSERT INTO data_sources (
        source_name,
        source_type,
        status,
        layer_status,
        connection_method,
        description,
        updated_at
    )
    VALUES (
        :source_name,
        :source_type,
        :status,
        :layer_status,
        :connection_method,
        :description,
        :updated_at
    )
    ON CONFLICT (source_name)
    DO UPDATE SET
        source_type = EXCLUDED.source_type,
        status = EXCLUDED.status,
        layer_status = EXCLUDED.layer_status,
        connection_method = EXCLUDED.connection_method,
        description = EXCLUDED.description,
        updated_at = EXCLUDED.updated_at;
    """)

    with engine.begin() as connection:
        for source in sources:
            source["updated_at"] = datetime.now()
            connection.execute(query, source)


def get_data_sources() -> pd.DataFrame:
    seed_data_sources()

    query = """
    SELECT
        source_name,
        source_type,
        status,
        layer_status,
        connection_method,
        description,
        updated_at
    FROM data_sources
    ORDER BY
        CASE
            WHEN status = 'active' THEN 1
            WHEN status = 'planned' THEN 2
            ELSE 3
        END,
        source_name;
    """

    return pd.read_sql(query, engine)


def get_stackoverflow_source_metrics() -> dict:
    metrics = {
        "records_loaded": 0,
        "last_pipeline_status": "No runs",
        "last_quality_status": "No checks"
    }

    try:
        df_records = pd.read_sql(
            "SELECT COUNT(*) AS total FROM stackoverflow_tags;",
            engine
        )
        metrics["records_loaded"] = int(df_records.iloc[0]["total"])
    except Exception:
        pass

    try:
        df_pipeline = pd.read_sql(
            """
            SELECT status
            FROM pipeline_runs
            ORDER BY started_at DESC
            LIMIT 1;
            """,
            engine
        )
        if not df_pipeline.empty:
            metrics["last_pipeline_status"] = str(df_pipeline.iloc[0]["status"])
    except Exception:
        pass

    try:
        df_quality = pd.read_sql(
            """
            SELECT status
            FROM data_quality_runs
            ORDER BY checked_at DESC
            LIMIT 1;
            """,
            engine
        )
        if not df_quality.empty:
            metrics["last_quality_status"] = str(df_quality.iloc[0]["status"])
    except Exception:
        pass

    return metrics
