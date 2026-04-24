import re

def checkEmailvalid(emailString):
    """
    Validate email format using regex.
    Returns True if email is valid, else False.
    """
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'

    if not isinstance(emailString, str):
        return False
    
    return re.match(pattern, emailString) is not None
