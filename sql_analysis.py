import pandas as pd
import sqlite3

df = pd.read_csv('netflix_titles.csv')
conn = sqlite3.connect('netflix.db')
df.to_sql('netflix_data', conn, if_exists='replace', index=False)

query = """
SELECT country, COUNT(*) as total_content
FROM netflix_data
WHERE country IS NOT NULL
GROUP BY country
ORDER BY total_content DESC
LIMIT 5
"""

result = pd.read_sql_query(query, conn)
print("\n--- SQL Query Executed Successfully! ---")
print("Top 5 Countries on Netflix:")
print(result)
print("---------------------------------------\n")
conn.close()
