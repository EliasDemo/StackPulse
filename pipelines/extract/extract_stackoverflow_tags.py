from pathlib import Path
from google.cloud import bigquery
from app.common.config import GCP_PROJECT_ID

OUTPUT_PATH = Path("data/raw/stackoverflow_tags.csv")


def extract_stackoverflow_tags(limit: int = 1000) -> None:
    client = bigquery.Client(project=GCP_PROJECT_ID)

    query = f"""
    SELECT
        id,
        tag_name,
        count,
        excerpt_post_id,
        wiki_post_id
    FROM `bigquery-public-data.stackoverflow.tags`
    ORDER BY count DESC
    LIMIT {limit}
    """

    df = client.query(query).to_dataframe()

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUTPUT_PATH, index=False, encoding="utf-8")

    print(f"Extracted {len(df)} records to {OUTPUT_PATH}")


if __name__ == "__main__":
    extract_stackoverflow_tags()
