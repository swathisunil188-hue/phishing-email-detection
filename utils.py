import re

SUSPICIOUS_KEYWORDS = [
    "urgent",
    "verify",
    "password",
    "bank",
    "login",
    "click",
    "winner",
    "prize",
    "claim",
    "account",
    "update",
    "suspended",
    "lottery"
]

def count_urls(text):
    pattern = r'https?://\S+|www\.\S+'
    return len(re.findall(pattern, text))

def count_keywords(text):
    text = text.lower()

    count = 0

    for keyword in SUSPICIOUS_KEYWORDS:
        if keyword in text:
            count += 1

    return count

def count_special_characters(text):
    return sum(
        not char.isalnum() and not char.isspace()
        for char in text
    )

def get_email_length(text):
    return len(text)