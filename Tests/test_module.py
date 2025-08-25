def safe_divide(a: float, b: float) -> float:
    """
    Divides a by b, handling division by zero.
    Returns 'inf' if b == 0.
    """
    try:
        return a / b
    except ZeroDivisionError:
        return float('inf')
    
def safe_string_append(a, b):
    """
    Adds two strings together.
    Returns None if one of the variables isn't a string or isn't supposed to be converted into string.
    """
    _listOfTypes = [str, int, float, complex, bool]
    if type(a) in _listOfTypes and type(b) in _listOfTypes:
        return str(a) + str(b)
    else:
        return None