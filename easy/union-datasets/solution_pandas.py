# Union Datasets (Easy) · pandas
# https://leetdata.ai/problems/union-datasets
# Accepted on leetdata.ai · 2026-12-14

# Tables are pre-loaded as pandas DataFrames: online_orders, store_orders
# pd (pandas) and np (numpy) are available
# Assign your result DataFrame to 'result'

result = pd.concat([
    online_orders.assign(source="online"),
    store_orders.assign(source="store"),
], ignore_index=True)[["customer_name", "amount", "order_date", "source"]]
