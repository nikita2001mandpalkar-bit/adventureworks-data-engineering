# Trim Whitespace (Medium) · pandas
# https://leetdata.ai/problems/trim-whitespace
# Accepted on leetdata.ai · 2026-12-27

# Tables are pre-loaded as pandas DataFrames: contacts
# pd (pandas) and np (numpy) are available
# Assign your result DataFrame to 'result'

result = contacts.assign(
    first_name=contacts["first_name"].str.strip(),
    last_name=contacts["last_name"].str.strip(),
    email=contacts["email"].str.strip(),
    phone=contacts["phone"].str.strip(),
)
