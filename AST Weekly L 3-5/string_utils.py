def reverse_string(s: str) -> str:
    """Reverse a string."""
    """syntax: sequence[start:stop:step]
    start: where to begin
    stop: where to end (not included)
    step: how many positiopns to move each time
     
     where start and end are omitted, so Pyhon uses the wh and -1 means move backward one character at a time
     """
    return s[::-1]

def is_palindrome(s: str) -> bool:
    """Check if a string is a palindrome (ignoring case and space
        split() without arguments splits on whitespace
               "race car" .split() => ["race" , "car"] 
               ' ".join(['race', 'car']) => "race car"
               )."""

    cleaned - 
    s = s.replace(" ", "").lower()
    return s == reverse_string(s)