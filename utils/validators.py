
import re
MAX_TRAVELLERS = 100
MAX_DAYS = 60
def positive_number(value, name="value", allow_zero=False):
    try: number = float(value)
    except (TypeError, ValueError): raise ValueError(f"{name} must be numeric.")
    if number < 0 or (number == 0 and not allow_zero): raise ValueError(f"{name} must be {'non-negative' if allow_zero else 'greater than zero'}.")
    return number
def positive_int(value, name="value", allow_zero=False, maximum=None):
    try:
        if isinstance(value, bool) or int(value) != float(value): raise ValueError
        number = int(value)
    except (TypeError, ValueError): raise ValueError(f"{name} must be a whole number.")
    if number < 0 or (number == 0 and not allow_zero): raise ValueError(f"{name} must be {'non-negative' if allow_zero else 'greater than zero'}.")
    if maximum is not None and number > maximum: raise ValueError(f"{name} cannot exceed {maximum}.")
    return number
def valid_email(email):
    return bool(re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", str(email or "")))
def clean_category(value):
    value = str(value or "").strip()
    if not value or len(value) > 60: raise ValueError("Category must contain 1–60 characters.")
    return value
