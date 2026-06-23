from pathlib import Path
import pandas as pd

RAW_PATH = Path("data/raw/stackoverflow_question_metrics.csv")
PROCESSED_PATH = Path("data/processed/stackoverflow_question_metrics_clean.csv")


def transform_question_metrics() -> int:
    if not RAW_PATH.exists():
        raise FileNotFoundError(f"Raw file not found: {RAW_PATH}")

    df = pd.read_csv(RAW_PATH)

    required_columns = [
        "year",
        "tag_name",
        "questions",
        "answered_questions",
        "accepted_answer_questions",
        "unanswered_questions",
        "answer_rate",
        "accepted_answer_rate",
        "avg_views",
        "avg_score"
    ]

    missing_columns = [column for column in required_columns if column not in df.columns]

    if missing_columns:
        raise ValueError(f"Missing required columns: {missing_columns}")

    df = df[required_columns].copy()

    df["tag_name"] = df["tag_name"].astype("string").str.strip()
    df = df[df["tag_name"].notna()]
    df = df[df["tag_name"] != ""]

    numeric_columns = [
        "year",
        "questions",
        "answered_questions",
        "accepted_answer_questions",
        "unanswered_questions",
        "answer_rate",
        "accepted_answer_rate",
        "avg_views",
        "avg_score"
    ]

    for column in numeric_columns:
        df[column] = pd.to_numeric(df[column], errors="coerce")

    df = df.dropna(
        subset=[
            "year",
            "questions",
            "answer_rate",
            "accepted_answer_rate"
        ]
    )

    df = df[df["questions"] >= 0]
    df = df[df["answered_questions"] >= 0]
    df = df[df["accepted_answer_questions"] >= 0]
    df = df[df["unanswered_questions"] >= 0]
    df = df[df["answer_rate"] >= 0]
    df = df[df["accepted_answer_rate"] >= 0]

    df = df.drop_duplicates(subset=["year", "tag_name"])
    df = df.sort_values(by=["year", "questions"], ascending=[False, False])

    PROCESSED_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(PROCESSED_PATH, index=False, encoding="utf-8")

    print(f"Transformed {len(df)} records to {PROCESSED_PATH}")

    return len(df)


if __name__ == "__main__":
    transform_question_metrics()
