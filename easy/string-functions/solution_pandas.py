# String Functions (Easy) · pandas
# https://leetdata.ai/problems/string-functions
# Accepted on leetdata.ai · 2026-12-14

# Tables are pre-loaded as pandas DataFrames: users
# pd (pandas) and np (numpy) are available
# Assign your result DataFrame to 'result'

result = users.assign(
    username_upper=users["username"].str.upper(),
    email_lower=users["email"].str.lower(),
    username_length=users["username"].str.len(),
)[["username_upper", "email_lower", "username_length"]]
