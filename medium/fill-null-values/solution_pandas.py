# Fill Null Values (Medium) · pandas
# https://leetdata.ai/problems/fill-null-values
# Accepted on leetdata.ai · 2026-12-22

# Tables are pre-loaded as pandas DataFrames: products
# pd (pandas) and np (numpy) are available
# Assign your result DataFrame to 'result'

result = products.assign(
    category=products["category"].fillna("Uncategorized"),
    price=products["price"].fillna(0),
    discount=products["discount"].fillna(0),
)
