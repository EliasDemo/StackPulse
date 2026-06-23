import pandas as pd
from fastapi import APIRouter, Query
from app.common.database import engine
from app.common.serialization import dataframe_to_records
from pipelines.run_stackoverflow_tags_pipeline import run_stackoverflow_tags_pipeline
from pipelines.run_question_metrics_pipeline import run_question_metrics_pipeline

router = APIRouter(prefix="/pipeline", tags=["pipeline"])


@router.get("/status")
def pipeline_status(pipeline_name: str | None = Query(default=None)):
    try:
        if pipeline_name:
            query = f"""
            SELECT
                id,
                pipeline_name,
                status,
                started_at,
                finished_at,
                records_processed,
                error_message
            FROM pipeline_runs
            WHERE pipeline_name = '{pipeline_name}'
            ORDER BY started_at DESC
            LIMIT 1;
            """
        else:
            query = """
            SELECT
                id,
                pipeline_name,
                status,
                started_at,
                finished_at,
                records_processed,
                error_message
            FROM pipeline_runs
            ORDER BY started_at DESC
            LIMIT 1;
            """

        df = pd.read_sql(query, engine)

        if df.empty:
            return {
                "status": "no_runs",
                "last_run": None
            }

        return {
            "status": str(df.iloc[0]["status"]),
            "last_run": dataframe_to_records(df)[0]
        }

    except Exception as error:
        return {
            "status": "error",
            "message": str(error)
        }


@router.post("/run-tags")
def run_tags_pipeline(limit: int = Query(default=1000, ge=100, le=10000)):
    return run_stackoverflow_tags_pipeline(limit=limit)


@router.post("/run-question-metrics")
def run_question_metrics_pipeline_endpoint(
    start_year: int = Query(default=2020, ge=2015, le=2025)
):
    return run_question_metrics_pipeline(start_year=start_year)


@router.get("/history")
def pipeline_history(
    limit: int = Query(default=20, ge=1, le=100),
    pipeline_name: str | None = Query(default=None)
):
    try:
        if pipeline_name:
            query = f"""
            SELECT
                id,
                pipeline_name,
                status,
                started_at,
                finished_at,
                records_processed,
                error_message
            FROM pipeline_runs
            WHERE pipeline_name = '{pipeline_name}'
            ORDER BY started_at DESC
            LIMIT {limit};
            """
        else:
            query = f"""
            SELECT
                id,
                pipeline_name,
                status,
                started_at,
                finished_at,
                records_processed,
                error_message
            FROM pipeline_runs
            ORDER BY started_at DESC
            LIMIT {limit};
            """

        df = pd.read_sql(query, engine)

        return {
            "limit": limit,
            "records": dataframe_to_records(df)
        }

    except Exception as error:
        return {
            "status": "error",
            "message": str(error)
        }
