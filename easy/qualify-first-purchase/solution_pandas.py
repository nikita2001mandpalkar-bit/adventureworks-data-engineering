# QUALIFY: First Purchase (Easy) · pandas
# https://leetdata.ai/problems/qualify-first-purchase
# Accepted on leetdata.ai · 2026-12-12

# Tables are pre-loaded as pandas DataFrames: purchases
# pd (pandas) and np (numpy) are available
# Assign your result DataFrame to 'result'

result = purchases.sort_values("purchase_time",ascending=True).drop_duplicates("customer_id")[
    ["customer_id", "purchase_time", "amount"]
].sort_values("customer_id").reset_index(drop=True)

print(result)
