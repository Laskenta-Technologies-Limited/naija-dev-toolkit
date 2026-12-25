"""Format checks for common Nigerian identifiers.

These only check the shape of the value. Verification against NIBSS or NIMC
must go through an approved provider.
"""

import re


def is_valid_bvn(value: str) -> bool:
    """Bank Verification Number: exactly 11 digits."""
    return bool(re.fullmatch(r"\d{11}", str(value).strip()))


def is_valid_nin(value: str) -> bool:
    """National Identification Number: exactly 11 digits."""
    return bool(re.fullmatch(r"\d{11}", str(value).strip()))


def is_valid_cac_rc(value: str) -> bool:
    """CAC registration number such as RC123456, BN1234567 or IT12345 (prefix plus digits)."""
    return bool(re.fullmatch(r"(RC|BN|IT|LP|LLP)\s?\d{1,8}", str(value).strip().upper()))


def mask_id(value: str, visible: int = 3) -> str:
    v = str(value).strip()
    return "*" * (len(v) - visible) + v[-visible:]
