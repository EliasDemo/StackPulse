from pathlib import Path
import pandas as pd
from app.common.database import engine

INPUT_PATH = Path("data/processed/stackoverflow_tags_clean.csv")
TABLE_NAME = "stackoverflow_tags"


def load_tags_to_postgres() -> None:
    if not INPUT_PATH.exists():
        raise FileNotFoundError(f"File not found: {INPUT_PATH}")

    df = pd.read_csv(INPUT_PATH)

    df.to_sql(
        TABLE_NAME,
        engine,
        if_exists="replace",
        index=False
    )

    print(f"Loaded {len(df)} records into PostgreSQL table: {TABLE_NAME}")


if __name__ == "__main__":
    load_tags_to_postgres()
