import pandas as pd
from app.common.pipeline_logger import start_pipeline_run, finish_pipeline_run
from pipelines.extract.extract_question_metrics import extract_stackoverflow_question_metrics
from pipelines.transform.transform_question_metrics import transform_question_metrics
from pipelines.load.load_question_metrics_to_postgres import load_question_metrics_to_postgres


PIPELINE_NAME = "stackoverflow_question_metrics_pipeline"


def run_question_metrics_pipeline(start_year: int = 2020) -> dict:
    run_id = start_pipeline_run(PIPELINE_NAME)

    try:
        extract_stackoverflow_question_metrics(start_year=start_year)
        transform_question_metrics()
        load_question_metrics_to_postgres()

        df = pd.read_csv("data/processed/stackoverflow_question_metrics_clean.csv")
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
            "message": "Question metrics pipeline executed successfully."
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
    result = run_question_metrics_pipeline()
    print(result)
