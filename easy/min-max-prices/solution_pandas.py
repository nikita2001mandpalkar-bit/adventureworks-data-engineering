# Min and Max Prices (Easy) · pandas
# https://leetdata.ai/problems/min-max-prices
# Accepted on leetdata.ai · 2026-12-14

# Tables are pre-loaded as pandas DataFrames: products
# pd (pandas) and np (numpy) are available
# Assign your result DataFrame to 'result'

result = products.groupby("category", as_index=False).agg(
    min_price=("price", "min"), max_price=("price", "max")
)
