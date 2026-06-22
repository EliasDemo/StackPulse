from fastapi import FastAPI

app = FastAPI(
    title="StackPulse API",
    description="Control API for the StackPulse Developer Trends Analytics Platform",
    version="0.1.0"
)


@app.get("/")
def root():
    return {
        "project": "StackPulse",
        "concept": "Focus On Analytics With StackOverflow Data",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "ok"
    }


@app.get("/pipeline/status")
def pipeline_status():
    return {
        "pipeline": "stackoverflow_analytics",
        "status": "pending",
        "last_run": None
    }
