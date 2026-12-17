# Limit Top Results (Easy) · pandas
# https://leetdata.ai/problems/limit-top-results
# Accepted on leetdata.ai · 2026-12-14

# Tables are pre-loaded as pandas DataFrames: scores
# pd (pandas) and np (numpy) are available
# Assign your result DataFrame to 'result'

result = scores.sort_values("score", ascending=False).head(5)[["player_name", "score"]]
