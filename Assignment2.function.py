import string

# Task 1
def replace_uppercase_with_lowercase(s):
    """Replace every uppercase letter with the same lowercase letter."""
    return s.lower()

# Task 2
def swap_case(s):
    """Swap uppercase to lowercase and lowercase to uppercase."""
    return s.swapcase()

# Task 3
def remove_uppercase(s):
    """Remove all uppercase letters from the string."""
    return ''.join(ch for ch in s if not ch.isupper())

# Task 4
def count_upper_lower(s):
    """Count the number of uppercase and lowercase letters."""
    upper_count = sum(1 for ch in s if ch.isupper())
    lower_count = sum(1 for ch in s if ch.islower())
    return upper_count, lower_count

# Task 5
def remove_non_letters(s):
    """Remove all characters that are not English letters."""
    return ''.join(ch for ch in s if ch.isalpha())

# Task 7
def format_names_table(names):
    """Format a list of names neatly in a table."""
    for name in names:
        print(name.ljust(15), "|", name.center(15), "|", name.rjust(15))

# Task 8
def clean_string(s):
    """
    1. Remove leading/trailing whitespace
    2. Remove punctuation
    3. Remove spaces
    """
    s = s.strip()
    s = ''.join(ch for ch in s if ch not in string.punctuation)
    s = s.replace(" ", "")
    return s

