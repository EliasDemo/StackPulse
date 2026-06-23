import pandas as pd
from app.common.database import engine


def get_analytics_insights() -> dict:
    tags_query = """
    SELECT
        COUNT(*) AS total_tags,
        SUM(count) AS total_questions,
        AVG(count) AS average_questions_per_tag
    FROM stackoverflow_tags;
    """

    latest_metrics_query = """
    WITH latest_year AS (
        SELECT MAX(year) AS year
        FROM stackoverflow_question_metrics
    )
    SELECT
        year,
        tag_name,
        questions,
        unanswered_questions,
        answer_rate,
        accepted_answer_rate,
        avg_views,
        avg_score
    FROM stackoverflow_question_metrics
    WHERE year = (SELECT year FROM latest_year)
    ORDER BY questions DESC;
    """

    top10_query = """
    SELECT
        SUM(top_10_count) / NULLIF(SUM(total_count), 0) * 100 AS top10_share_percent
    FROM (
        SELECT
            (SELECT SUM(count) FROM (
                SELECT count
                FROM stackoverflow_tags
                ORDER BY count DESC
                LIMIT 10
            ) t1) AS top_10_count,
            (SELECT SUM(count) FROM stackoverflow_tags) AS total_count
    ) x;
    """

    pipeline_query = """
    SELECT
        pipeline_name,
        status,
        records_processed,
        started_at,
        finished_at
    FROM pipeline_runs
    ORDER BY started_at DESC;
    """

    try:
        tags_summary = pd.read_sql(tags_query, engine).iloc[0]
        metrics_df = pd.read_sql(latest_metrics_query, engine)
        top10_share = pd.read_sql(top10_query, engine).iloc[0]["top10_share_percent"]
        pipeline_df = pd.read_sql(pipeline_query, engine)

        total_tags = int(tags_summary["total_tags"]) if pd.notna(tags_summary["total_tags"]) else 0
        total_questions = int(tags_summary["total_questions"]) if pd.notna(tags_summary["total_questions"]) else 0
        average_questions_per_tag = round(float(tags_summary["average_questions_per_tag"]), 2) if pd.notna(tags_summary["average_questions_per_tag"]) else 0.0

        findings = []
        recommendations = []

        if not metrics_df.empty:
            leader = metrics_df.sort_values("questions", ascending=False).iloc[0]
            hardest_to_answer = metrics_df.sort_values("answer_rate", ascending=True).iloc[0]
            easiest_to_answer = metrics_df.sort_values("answer_rate", ascending=False).iloc[0]
            most_unanswered = metrics_df.sort_values("unanswered_questions", ascending=False).iloc[0]
            most_viewed = metrics_df.sort_values("avg_views", ascending=False).iloc[0]

            findings.append({
                "title": "Leading technology tag",
                "message": f"{leader['tag_name']} leads the latest-year dataset with {int(leader['questions']):,} questions.",
                "severity": "info"
            })

            findings.append({
                "title": "Lowest answer rate",
                "message": f"{hardest_to_answer['tag_name']} has the lowest answer rate at {float(hardest_to_answer['answer_rate']):.2f}%, suggesting higher unresolved demand.",
                "severity": "warning"
            })

            findings.append({
                "title": "Highest answer rate",
                "message": f"{easiest_to_answer['tag_name']} has the highest answer rate at {float(easiest_to_answer['answer_rate']):.2f}%, indicating stronger community resolution.",
                "severity": "success"
            })

            findings.append({
                "title": "Most unanswered questions",
                "message": f"{most_unanswered['tag_name']} has the highest unanswered volume with {int(most_unanswered['unanswered_questions']):,} unanswered questions.",
                "severity": "warning"
            })

            findings.append({
                "title": "Highest average views",
                "message": f"{most_viewed['tag_name']} has the highest average views at {float(most_viewed['avg_views']):.2f}, which may indicate higher complexity or research interest.",
                "severity": "info"
            })

        if pd.notna(top10_share):
            findings.append({
                "title": "Top 10 concentration",
                "message": f"The top 10 Stack Overflow tags represent {float(top10_share):.2f}% of the loaded question volume.",
                "severity": "info"
            })

        if not pipeline_df.empty:
            latest_tags_run = pipeline_df[pipeline_df["pipeline_name"] == "stackoverflow_tags_pipeline"]
            latest_question_run = pipeline_df[pipeline_df["pipeline_name"] == "stackoverflow_question_metrics_pipeline"]

            if not latest_tags_run.empty:
                row = latest_tags_run.iloc[0]
                findings.append({
                    "title": "Tags pipeline health",
                    "message": f"The latest tags pipeline finished with status '{row['status']}' and processed {int(row['records_processed']):,} records.",
                    "severity": "success" if str(row["status"]).lower() == "success" else "warning"
                })

            if not latest_question_run.empty:
                row = latest_question_run.iloc[0]
                findings.append({
                    "title": "Question metrics pipeline health",
                    "message": f"The latest question metrics pipeline finished with status '{row['status']}' and processed {int(row['records_processed']):,} records.",
                    "severity": "success" if str(row["status"]).lower() == "success" else "warning"
                })

        recommendations.append({
            "title": "Track difficult technologies",
            "message": "Prioritize analysis of technologies with low answer rate and high unanswered volume to identify support gaps."
        })

        recommendations.append({
            "title": "Expand question-level coverage",
            "message": "Add more years and more tags to observe whether answer-rate difficulty is persistent over time."
        })

        recommendations.append({
            "title": "Add external comparison source",
            "message": "Integrate GitHub or package registry data to compare Stack Overflow demand with real ecosystem adoption."
        })

        recommendations.append({
            "title": "Create difficulty score",
            "message": "Build a composite score using unanswered questions, answer rate, average views and score to rank technology complexity."
        })

        return {
            "summary": {
                "total_tags": total_tags,
                "total_questions": total_questions,
                "average_questions_per_tag": average_questions_per_tag
            },
            "findings": findings,
            "recommendations": recommendations
        }

    except Exception as error:
        return {
            "summary": {
                "total_tags": 0,
                "total_questions": 0,
                "average_questions_per_tag": 0
            },
            "findings": [
                {
                    "title": "Insights generation error",
                    "message": str(error),
                    "severity": "warning"
                }
            ],
            "recommendations": []
        }
