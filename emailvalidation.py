import re

EMAIL_REGEX = re.compile(
    r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$'
)

def is_valid_email(email: str) -> bool:
    """Return True if email matches basic valid pattern."""
    return bool(EMAIL_REGEX.match(email))

# Examples
print(is_valid_email("user.name@example.com"))       # True
print(is_valid_email("user@example"))                # False
print(is_valid_email("user@sub.domain.co.uk"))       # True
print(is_valid_email("invalid@@example.com"))        # False
