# Like Pattern Match (Easy) · pandas
# https://leetdata.ai/problems/like-pattern-match
# Accepted on leetdata.ai · 2026-12-14

# Tables are pre-loaded as pandas DataFrames: products
# pd (pandas) and np (numpy) are available
# Assign your result DataFrame to 'result'

# LIKE 'Wireless%' = the string starts with "Wireless"
result = products[products["product_name"].str.startswith("Wireless")][["product_name", "price"]]
