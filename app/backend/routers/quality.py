from fastapi import APIRouter, Query
from app.common.data_quality import run_data_quality_checks, get_quality_history
from app.common.question_metrics_quality import (
    run_question_metrics_quality_checks,
    get_question_metrics_quality_history
)
from app.common.serialization import dataframe_to_records

router = APIRouter(prefix="/quality", tags=["quality"])


@router.post("/run")
def run_quality_checks():
    df = run_data_quality_checks()

    passed = len(df[df["status"] == "passed"])
    failed = len(df[df["status"] == "failed"])

    return {
        "dataset": "stackoverflow_tags",
        "checks_executed": len(df),
        "passed": passed,
        "failed": failed,
        "records": dataframe_to_records(df)
    }


@router.get("/history")
def quality_history(limit: int = Query(default=50, ge=1, le=200)):
    df = get_quality_history(limit=limit)

    return {
        "dataset": "stackoverflow_tags",
        "limit": limit,
        "records": dataframe_to_records(df)
    }


@router.post("/question-metrics/run")
def run_question_metrics_quality():
    df = run_question_metrics_quality_checks()

    passed = len(df[df["status"] == "passed"])
    failed = len(df[df["status"] == "failed"])

    return {
        "dataset": "stackoverflow_question_metrics",
        "checks_executed": len(df),
        "passed": passed,
        "failed": failed,
        "records": dataframe_to_records(df)
    }


@router.get("/question-metrics/history")
def question_metrics_quality_history(limit: int = Query(default=50, ge=1, le=200)):
    df = get_question_metrics_quality_history(limit=limit)

    return {
        "dataset": "stackoverflow_question_metrics",
        "limit": limit,
        "records": dataframe_to_records(df)
    }
