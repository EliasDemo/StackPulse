import pandas as pd
from app.common.database import engine

query = """
SELECT
    tag_name,
    count
FROM stackoverflow_tags
ORDER BY count DESC
LIMIT 10;
"""

df = pd.read_sql(query, engine)

print(df)
