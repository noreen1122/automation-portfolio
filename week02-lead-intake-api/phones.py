import re


def normalize_pk_phone(phone: str) -> str:
    """Normalize Pakistani mobile numbers to +923XXXXXXXXX; raise ValueError if invalid."""
    cleaned = re.sub(r"[\s\-()]", "", phone.strip())
    if cleaned.startswith("+92"):
        digits = cleaned[3:]
    elif cleaned.startswith("92"):
        digits = cleaned[2:]
    elif cleaned.startswith("0"):
        digits = cleaned[1:]
    else:
        raise ValueError("Phone number must start with +92, 92, or 0")

    if not re.fullmatch(r"3\d{9}", digits):
        raise ValueError("Invalid Pakistani mobile number")

    return f"+92{digits}"
