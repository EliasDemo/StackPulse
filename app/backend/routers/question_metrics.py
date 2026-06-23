from fastapi import APIRouter
from app.common.question_metrics_queries import (
    get_question_metrics_summary,
    get_question_metrics_by_year,
    get_latest_question_metrics
)
from app.common.serialization import dataframe_to_records
from pipelines.run_question_metrics_pipeline import run_question_metrics_pipeline

router = APIRouter(prefix="/question-metrics", tags=["question-metrics"])


@router.get("/summary")
def question_metrics_summary():
    return get_question_metrics_summary()


@router.get("/by-year")
def question_metrics_by_year():
    df = get_question_metrics_by_year()

    return {
        "records": dataframe_to_records(df)
    }


@router.get("/latest")
def latest_question_metrics():
    df = get_latest_question_metrics()

    return {
        "records": dataframe_to_records(df)
    }


@router.post("/run")
def run_question_metrics(start_year: int = 2020):
    return run_question_metrics_pipeline(start_year=start_year)
