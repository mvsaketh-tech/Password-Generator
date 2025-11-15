import random
import string


def check_strength(pwd: str) -> str:
    length = len(pwd)
    has_digit = any(char.isdigit() for char in pwd)
    has_upper = any(char.isupper() for char in pwd)
    has_lower = any(char.islower() for char in pwd)
    has_special = any(char in string.punctuation for char in pwd)

    types_used = sum([has_digit, has_upper, has_lower, has_special])

    if length < 8:
        return "Weak"
    elif types_used <= 2:
        return "Medium"
    elif types_used >= 3 and length < 12:
        return "Medium"
    elif types_used >= 3 and length >= 12:
        return "Strong"
    elif types_used == 4 and length >= 14:
        return "Very Strong"
    else:
        return "Weak"


def generate_password(length: int, include_digits=True, include_special=True, exclude_similar=False) -> str | None:
    letters = string.ascii_letters
    digits = string.digits
    symbols = string.punctuation

    if exclude_similar:
        for ch in ['l', '1', 'I', 'O', '0', 'o']:
            letters = letters.replace(ch, '')
            digits = digits.replace(ch, '')
            symbols = symbols.replace(ch, '')

    pool = letters
    if include_digits:
        pool += digits
    if include_special:
        pool += symbols

    if not pool:
        return None

    password_chars = []
    if include_digits:
        password_chars.append(random.choice(digits))
    if include_special:
        password_chars.append(random.choice(symbols))
    password_chars.append(random.choice(string.ascii_uppercase))

    remaining = length - len(password_chars)
    password_chars += random.choices(pool, k=remaining)
    random.shuffle(password_chars)
    return ''.join(password_chars)