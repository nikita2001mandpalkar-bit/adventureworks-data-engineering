# In Operator Filter (Easy) · pandas
# https://leetdata.ai/problems/in-operator-filter
# Accepted on leetdata.ai · 2026-12-14

# Tables are pre-loaded as pandas DataFrames: employees
# pd (pandas) and np (numpy) are available
# Assign your result DataFrame to 'result'

result = employees[employees["department"].isin(['Engineering','Marketing','Finance'])][["name", "department", "salary"]]
