# Custom Sort Priority (Easy) · pandas
# https://leetdata.ai/problems/custom-sort-priority
# Accepted on leetdata.ai · 2026-12-14

# Tables are pre-loaded as pandas DataFrames: tickets
# pd (pandas) and np (numpy) are available
# Assign your result DataFrame to 'result'

rank_map = {"critical": 1, "high": 2, "medium": 3, "low": 4}
result = tickets.assign(sort_rank=tickets["priority"].map(rank_map))
