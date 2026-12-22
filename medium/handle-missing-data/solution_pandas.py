# Handle Missing Data (Medium) · pandas
# https://leetdata.ai/problems/handle-missing-data
# Accepted on leetdata.ai · 2026-12-22

# Tables are pre-loaded as pandas DataFrames: employee_records
# pd (pandas) and np (numpy) are available
# Assign your result DataFrame to 'result'

kept = employee_records[employee_records["hire_date"].notna()]
result = kept.assign(
    department=kept["department"].fillna("Unassigned"),
    salary=kept["salary"].fillna(0),
    performance_rating=kept["performance_rating"].fillna(3),
)
