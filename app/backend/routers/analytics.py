from fastapi import APIRouter, Query
from app.common.analytics_queries import (
    get_top_tags,
    get_tag_summary,
    get_available_tags,
    get_tags_for_comparison
)
from app.common.serialization import dataframe_to_records

router = APIRouter(prefix="/analytics", tags=["analytics"])


@router.get("/summary")
def analytics_summary():
    return get_tag_summary()


@router.get("/top-tags")
def top_tags(limit: int = Query(default=20, ge=1, le=100)):
    df = get_top_tags(limit=limit)
    return {
        "limit": limit,
        "records": dataframe_to_records(df)
    }


@router.get("/available-tags")
def available_tags(limit: int = Query(default=300, ge=1, le=1000)):
    return {
        "limit": limit,
        "tags": get_available_tags(limit=limit)
    }


@router.get("/compare")
def compare_tags(tags: list[str] = Query(default=[])):
    df = get_tags_for_comparison(tags)

    return {
        "selected_tags": tags,
        "records": dataframe_to_records(df)
    }
