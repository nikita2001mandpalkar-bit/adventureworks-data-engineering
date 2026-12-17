# Sort Products (Easy) · pandas
# https://leetdata.ai/problems/sort-products
# Accepted on leetdata.ai · 2026-12-14

# Tables are pre-loaded as pandas DataFrames: products
# pd (pandas) and np (numpy) are available
# Assign your result DataFrame to 'result'

result = products.sort_values(["category", "price"], ascending=[True, False])[
    ["name", "category", "price"]
]
