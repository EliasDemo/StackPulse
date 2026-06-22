from google.cloud import bigquery

client = bigquery.Client(project="stackpulse-franc-2026")

query = """
SELECT
    tag_name,
    count
FROM `bigquery-public-data.stackoverflow.tags`
ORDER BY count DESC
LIMIT 10
"""

df = client.query(query).to_dataframe()

print(df)
