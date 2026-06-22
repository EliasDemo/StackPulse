from datetime import datetime
from sqlalchemy import text
from app.common.database import engine


def initialize_pipeline_runs_table() -> None:
    query = """
    CREATE TABLE IF NOT EXISTS pipeline_runs (
        id SERIAL PRIMARY KEY,
        pipeline_name VARCHAR(150) NOT NULL,
        status VARCHAR(50) NOT NULL,
        started_at TIMESTAMP NOT NULL,
        finished_at TIMESTAMP NULL,
        records_processed INTEGER DEFAULT 0,
        error_message TEXT NULL
    );
    """

    with engine.begin() as connection:
        connection.execute(text(query))


def start_pipeline_run(pipeline_name: str) -> int:
    initialize_pipeline_runs_table()

    query = text("""
    INSERT INTO pipeline_runs (
        pipeline_name,
        status,
        started_at
    )
    VALUES (
        :pipeline_name,
        'running',
        :started_at
    )
    RETURNING id;
    """)

    with engine.begin() as connection:
        result = connection.execute(
            query,
            {
                "pipeline_name": pipeline_name,
                "started_at": datetime.now()
            }
        )

        return int(result.fetchone()[0])


def finish_pipeline_run(
    run_id: int,
    status: str,
    records_processed: int = 0,
    error_message: str | None = None
) -> None:
    query = text("""
    UPDATE pipeline_runs
    SET
        status = :status,
        finished_at = :finished_at,
        records_processed = :records_processed,
        error_message = :error_message
    WHERE id = :run_id;
    """)

    with engine.begin() as connection:
        connection.execute(
            query,
            {
                "run_id": run_id,
                "status": status,
                "finished_at": datetime.now(),
                "records_processed": records_processed,
                "error_message": error_message
            }
        )
