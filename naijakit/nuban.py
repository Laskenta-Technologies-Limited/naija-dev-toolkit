"""NUBAN (Nigeria Uniform Bank Account Number) check digit validation.

A NUBAN is 10 digits: a 9 digit serial number followed by a check digit. The
check digit is computed from the bank's institution code and the serial using
the CBN weights 3, 7, 3, 3, 7, 3 ... and the rule check = (10 - sum % 10) % 10.

The revised CBN standard uses 6 digit institution codes. Commercial banks keep
their 3 digit code padded as "000" + code, so both forms give the same result.

Passing the check only proves the number is well formed for that bank. To
confirm the account exists and get the account name, call your payment
provider's account name enquiry endpoint.
"""

from __future__ import annotations

import re

WEIGHTS = [3, 7, 3, 3, 7, 3, 3, 7, 3, 3, 7, 3, 3, 7, 3]

BANK_CODES = {
    "044": "Access Bank",
    "023": "Citibank Nigeria",
    "050": "Ecobank Nigeria",
    "070": "Fidelity Bank",
    "011": "First Bank of Nigeria",
    "214": "First City Monument Bank",
    "058": "Guaranty Trust Bank",
    "301": "Jaiz Bank",
    "082": "Keystone Bank",
    "076": "Polaris Bank",
    "221": "Stanbic IBTC Bank",
    "068": "Standard Chartered Bank",
    "232": "Sterling Bank",
    "032": "Union Bank of Nigeria",
    "033": "United Bank for Africa",
    "215": "Unity Bank",
    "035": "Wema Bank",
    "057": "Zenith Bank",
}


def _institution_code(bank_code: str) -> str:
    code = re.sub(r"\D", "", str(bank_code))
    if len(code) == 3:
        return "000" + code
    if len(code) == 6:
        return code
    raise ValueError("bank code must have 3 or 6 digits")


def check_digit(bank_code: str, serial: str) -> int:
    serial = re.sub(r"\D", "", str(serial))
    if len(serial) != 9:
        raise ValueError("serial number must have 9 digits")
    digits = _institution_code(bank_code) + serial
    total = sum(int(d) * w for d, w in zip(digits, WEIGHTS))
    return (10 - total % 10) % 10


def is_valid(account_number: str, bank_code: str) -> bool:
    acct = re.sub(r"\D", "", str(account_number))
    if len(acct) != 10:
        return False
    return check_digit(bank_code, acct[:9]) == int(acct[9])


def possible_banks(account_number: str, bank_codes: dict | None = None) -> list[tuple[str, str]]:
    """Banks for which the account number passes the check digit test.

    Useful to pre fill a bank dropdown; roughly one bank in ten will match by chance.
    """
    codes = bank_codes or BANK_CODES
    return [(code, name) for code, name in codes.items() if is_valid(account_number, code)]


def generate(bank_code: str, serial: str) -> str:
    """Build a valid NUBAN for a serial number, handy for test fixtures."""
    return re.sub(r"\D", "", str(serial)) + str(check_digit(bank_code, serial))
