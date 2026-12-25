"""Nigerian mobile number normalisation, validation and network lookup.

Note: since mobile number portability started in 2013, a prefix shows the
network a number was first issued on, which may differ from its current network.
"""

from __future__ import annotations

import re

NETWORK_PREFIXES = {
    "MTN": ["0703", "0704", "0706", "0803", "0806", "0810", "0813", "0814", "0816", "0903", "0906",
            "0913", "0916", "07025", "07026"],
    "Airtel": ["0701", "0708", "0802", "0808", "0812", "0901", "0902", "0904", "0907", "0912"],
    "Glo": ["0705", "0805", "0807", "0811", "0815", "0905", "0915"],
    "9mobile": ["0809", "0817", "0818", "0908", "0909"],
}

_PREFIX_LOOKUP = sorted(
    ((p, net) for net, prefixes in NETWORK_PREFIXES.items() for p in prefixes),
    key=lambda t: len(t[0]), reverse=True,
)


class InvalidPhoneNumber(ValueError):
    pass


def normalize(number: str, fmt: str = "local") -> str:
    """Return the number as local (08031234567), international (+2348031234567) or e164 digits (2348031234567)."""
    digits = re.sub(r"\D", "", str(number))
    if digits.startswith("234") and len(digits) == 13:
        local = "0" + digits[3:]
    elif digits.startswith("0") and len(digits) == 11:
        local = digits
    elif len(digits) == 10 and digits[0] in "789":
        local = "0" + digits
    else:
        raise InvalidPhoneNumber(f"Not a valid Nigerian mobile number: {number!r}")
    if local[1] not in "789" or local[2] not in "01":
        raise InvalidPhoneNumber(f"Not a valid Nigerian mobile number: {number!r}")
    if fmt == "local":
        return local
    if fmt == "international":
        return "+234" + local[1:]
    if fmt == "e164":
        return "234" + local[1:]
    raise ValueError("fmt must be 'local', 'international' or 'e164'")


def is_valid(number: str) -> bool:
    try:
        normalize(number)
        return True
    except InvalidPhoneNumber:
        return False


def network(number: str) -> str | None:
    """Return the original network for the number's prefix, or None if unknown."""
    local = normalize(number)
    for prefix, net in _PREFIX_LOOKUP:
        if local.startswith(prefix):
            return net
    return None


def mask(number: str) -> str:
    """08031234567 -> 0803****567, handy for receipts and logs."""
    local = normalize(number)
    return local[:4] + "****" + local[-3:]
