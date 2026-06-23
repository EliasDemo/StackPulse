from fastapi import FastAPI
from app.backend.routers import (
    analytics,
    pipeline,
    quality,
    sources,
    settings,
    insights,
    question_metrics
)

app = FastAPI(
    title="StackPulse API",
    description="Control API for the StackPulse Developer Trends Analytics Platform",
    version="0.4.0"
)

app.include_router(analytics.router)
app.include_router(pipeline.router)
app.include_router(quality.router)
app.include_router(sources.router)
app.include_router(settings.router)
app.include_router(insights.router)
app.include_router(question_metrics.router)


@app.get("/")
def root():
    return {
        "project": "StackPulse",
        "concept": "Focus On Analytics With StackOverflow Data",
        "status": "running",
        "version": "0.4.0"
    }


@app.get("/health")
def health_check():
    return {
        "status": "ok"
    }
