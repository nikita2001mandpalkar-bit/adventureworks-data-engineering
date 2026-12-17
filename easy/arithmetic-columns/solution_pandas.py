# Arithmetic Columns (Easy) · pandas
# https://leetdata.ai/problems/arithmetic-columns
# Accepted on leetdata.ai · 2026-12-13

# Tables are pre-loaded as pandas DataFrames: sales
# pd (pandas) and np (numpy) are available
# Assign your result DataFrame to 'result'

result = sales.assign(
    profit=sales["revenue"]-sales["cost"],
    margin_pct=((sales["revenue"]-sales["cost"])/sales["revenue"]*100).round(2),
)[["product_name", "revenue", "cost", "profit", "margin_pct"]]
