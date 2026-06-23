from pathlib import Path
from google.cloud import bigquery
from app.common.config import GCP_PROJECT_ID

OUTPUT_PATH = Path("data/raw/stackoverflow_question_metrics.csv")


def extract_stackoverflow_question_metrics(start_year: int = 2020) -> None:
    client = bigquery.Client(project=GCP_PROJECT_ID)

    query = f"""
    WITH selected_questions AS (
        SELECT
            EXTRACT(YEAR FROM creation_date) AS year,
            tag AS tag_name,
            id,
            answer_count,
            accepted_answer_id,
            view_count,
            score
        FROM `bigquery-public-data.stackoverflow.posts_questions`,
        UNNEST(SPLIT(tags, '|')) AS tag
        WHERE
            creation_date >= TIMESTAMP('{start_year}-01-01')
            AND tag IN (
                'javascript',
                'python',
                'java',
                'sql',
                'c#',
                'c++',
                'php',
                'android',
                'html',
                'css',
                'reactjs',
                'node.js',
                'mysql',
                'r',
                'json',
                'pandas',
                'docker',
                'kubernetes',
                'django',
                'spring'
            )
    )
    SELECT
        year,
        tag_name,
        COUNT(id) AS questions,
        SUM(CASE WHEN answer_count > 0 THEN 1 ELSE 0 END) AS answered_questions,
        SUM(CASE WHEN accepted_answer_id IS NOT NULL THEN 1 ELSE 0 END) AS accepted_answer_questions,
        SUM(CASE WHEN answer_count = 0 THEN 1 ELSE 0 END) AS unanswered_questions,
        ROUND(SAFE_DIVIDE(SUM(CASE WHEN answer_count > 0 THEN 1 ELSE 0 END), COUNT(id)) * 100, 2) AS answer_rate,
        ROUND(SAFE_DIVIDE(SUM(CASE WHEN accepted_answer_id IS NOT NULL THEN 1 ELSE 0 END), COUNT(id)) * 100, 2) AS accepted_answer_rate,
        ROUND(AVG(view_count), 2) AS avg_views,
        ROUND(AVG(score), 2) AS avg_score
    FROM selected_questions
    GROUP BY
        year,
        tag_name
    ORDER BY
        year DESC,
        questions DESC
    """

    df = client.query(query).to_dataframe()

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUTPUT_PATH, index=False, encoding="utf-8")

    print(f"Extracted {len(df)} question metric records to {OUTPUT_PATH}")


if __name__ == "__main__":
    extract_stackoverflow_question_metrics()
