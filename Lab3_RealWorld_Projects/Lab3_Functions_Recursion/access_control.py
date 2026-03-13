# access_control.py

# --- Compute access level ---
def compute_access_level(control_num, favorite_artist):
    """
    Compute access level based on formula:
    level = (control_num * 3) + len(favorite_artist)
    threshold = level + (control_num * 5)
    Returns: level, threshold
    """
    level = (control_num * 3) + len(favorite_artist)
    threshold = level + (control_num * 5)
    return level, threshold

# --- Validate access ---
def validate_access(level, threshold):
    """
    Validate access based on threshold
    Returns: True if granted, False if denied
    """
    return level >= threshold

# --- Decorator to log authorization ---
def audit_log(func):
    """
    Decorator that logs authorization granted or denied
    based on the boolean result of the wrapped function
    """
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        if result:
            print("Authorization Granted ✅")
        else:
            print("Authorization Denied ❌")
        return result
    return wrapper