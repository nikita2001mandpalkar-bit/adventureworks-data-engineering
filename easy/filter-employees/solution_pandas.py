# Filter Employees (Easy) · pandas
# https://leetdata.ai/problems/filter-employees
# Accepted on leetdata.ai · 2026-12-13

# Tables are pre-loaded as pandas DataFrames: employees
# pd (pandas) and np (numpy) are available
# Assign your result DataFrame to 'result'

result = employees[employees["salary"] >75000][["name", "department", "salary"]]
