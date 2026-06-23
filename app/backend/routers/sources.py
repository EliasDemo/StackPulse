from fastapi import APIRouter
from app.common.data_sources import get_data_sources, get_stackoverflow_source_metrics
from app.common.serialization import dataframe_to_records

router = APIRouter(prefix="/sources", tags=["sources"])


@router.get("/")
def sources():
    df = get_data_sources()

    return {
        "records": dataframe_to_records(df)
    }


@router.get("/stackoverflow/metrics")
def stackoverflow_metrics():
    return get_stackoverflow_source_metrics()
