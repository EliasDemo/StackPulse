from fastapi import APIRouter
from app.common.insights import get_analytics_insights

router = APIRouter(prefix="/insights", tags=["insights"])


@router.get("/")
def insights_root():
    return get_analytics_insights()


@router.get("/summary")
def insights_summary():
    return get_analytics_insights()
