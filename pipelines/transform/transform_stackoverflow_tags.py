from pathlib import Path
import pandas as pd

RAW_PATH = Path("data/raw/stackoverflow_tags.csv")
PROCESSED_PATH = Path("data/processed/stackoverflow_tags_clean.csv")


def transform_stackoverflow_tags() -> int:
    if not RAW_PATH.exists():
        raise FileNotFoundError(f"Raw file not found: {RAW_PATH}")

    df = pd.read_csv(RAW_PATH)

    required_columns = [
        "id",
        "tag_name",
        "count",
        "excerpt_post_id",
        "wiki_post_id"
    ]

    missing_columns = [column for column in required_columns if column not in df.columns]

    if missing_columns:
        raise ValueError(f"Missing required columns: {missing_columns}")

    df = df[required_columns].copy()

    df["tag_name"] = df["tag_name"].astype("string").str.strip()
    df = df[df["tag_name"].notna()]
    df = df[df["tag_name"] != ""]

    df = df[df["count"].notna()]
    df = df[df["count"] >= 0]

    df = df.drop_duplicates(subset=["tag_name"])

    df = df.sort_values(by="count", ascending=False)

    PROCESSED_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(PROCESSED_PATH, index=False, encoding="utf-8")

    print(f"Transformed {len(df)} records to {PROCESSED_PATH}")

    return len(df)


if __name__ == "__main__":
    transform_stackoverflow_tags()
