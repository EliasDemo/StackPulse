import pandas as pd
from app.common.pipeline_logger import start_pipeline_run, finish_pipeline_run
from pipelines.extract.extract_stackoverflow_tags import extract_stackoverflow_tags
from pipelines.transform.transform_stackoverflow_tags import transform_stackoverflow_tags
from pipelines.load.load_tags_to_postgres import load_tags_to_postgres


PIPELINE_NAME = "stackoverflow_tags_pipeline"


def run_stackoverflow_tags_pipeline(limit: int = 1000) -> dict:
    run_id = start_pipeline_run(PIPELINE_NAME)

    try:
        extract_stackoverflow_tags(limit=limit)
        transform_stackoverflow_tags()
        load_tags_to_postgres()

        df = pd.read_csv("data/processed/stackoverflow_tags_clean.csv")
        records_processed = len(df)

        finish_pipeline_run(
            run_id=run_id,
            status="success",
            records_processed=records_processed
        )

        return {
            "run_id": run_id,
            "status": "success",
            "records_processed": records_processed,
            "message": "Pipeline executed successfully."
        }

    except Exception as error:
        finish_pipeline_run(
            run_id=run_id,
            status="failed",
            records_processed=0,
            error_message=str(error)
        )

        return {
            "run_id": run_id,
            "status": "failed",
            "records_processed": 0,
            "message": str(error)
        }


if __name__ == "__main__":
    result = run_stackoverflow_tags_pipeline()
    print(result)
