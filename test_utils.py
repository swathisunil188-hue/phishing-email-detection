from utils import (
    count_urls,
    count_keywords,
    count_special_characters,
    get_email_length
)

email = """
URGENT!

Verify your bank account immediately.

Click here:
https://fake-bank-login.xyz
"""

print("URLs:", count_urls(email))
print("Keywords:", count_keywords(email))
print("Special Characters:", count_special_characters(email))
print("Email Length:", get_email_length(email))