# Scalar Subquery Filter (Easy) · pandas
# https://leetdata.ai/problems/scalar-subquery-filter
# Accepted on leetdata.ai · 2026-12-12

# Tables are pre-loaded as pandas DataFrames: products
# pd (pandas) and np (numpy) are available
# Assign your result DataFrame to 'result'

result = products[products["price"] == products["price"].max()]

print(result)
