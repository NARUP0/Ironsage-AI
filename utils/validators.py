import re


def validate_float(value, min_val=None, max_val=None):
    """Validate that a value is a float within optional bounds."""
    try:
        val = float(value)
    except (ValueError, TypeError):
        return False, "Must be a numeric value."
        
    if min_val is not None and val < min_val:
        return False, f"Value must be at least {min_val}."
    if max_val is not None and val > max_val:
        return False, f"Value must be no more than {max_val}."
        
    return True, val


def validate_int(value, min_val=None, max_val=None):
    """Validate that a value is an integer within optional bounds."""
    try:
        val = int(value)
    except (ValueError, TypeError):
        return False, "Must be a whole number."
        
    if min_val is not None and val < min_val:
        return False, f"Value must be at least {min_val}."
    if max_val is not None and val > max_val:
        return False, f"Value must be no more than {max_val}."
        
    return True, val


def validate_email(email):
    """Simple email syntax validator."""
    if not email or not isinstance(email, str):
        return False, "Email address is required."
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    if not re.match(pattern, email):
        return False, "Invalid email address format."
    return True, email.strip()


def validate_username(username):
    """Validate username length and alphanumeric requirement."""
    if not username or not isinstance(username, str):
        return False, "Username is required."
    username = username.strip()
    if len(username) < 3 or len(username) > 20:
        return False, "Username must be between 3 and 20 characters."
    if not username.isalnum():
        return False, "Username must contain only alphanumeric characters."
    return True, username


def validate_password(password):
    """Validate password strength rules."""
    if not password or not isinstance(password, str):
        return False, "Password is required."
    if len(password) < 6:
        return False, "Password must be at least 6 characters long."
    return True, password
