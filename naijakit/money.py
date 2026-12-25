"""Naira formatting, parsing, kobo conversion and amount in words (for cheques and invoices)."""

from __future__ import annotations

import re
from decimal import ROUND_HALF_UP, Decimal

ONES = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten",
        "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"]
TENS = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]
SCALES = [(10 ** 12, "trillion"), (10 ** 9, "billion"), (10 ** 6, "million"), (10 ** 3, "thousand")]


def _to_decimal(amount) -> Decimal:
    return Decimal(str(amount)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def format_naira(amount, symbol: str = "₦", decimals: bool = True) -> str:
    """format_naira(1234567.5) -> '₦1,234,567.50'"""
    value = _to_decimal(amount)
    sign = "-" if value < 0 else ""
    body = f"{abs(value):,.2f}" if decimals else f"{abs(value):,.0f}"
    return f"{sign}{symbol}{body}"


def parse_naira(text: str) -> Decimal:
    """parse_naira('NGN 1,250.75') -> Decimal('1250.75'). Accepts ₦, NGN or N prefixes and k or m suffixes."""
    s = str(text).strip().lower().replace(",", "").replace(" ", "")
    for token in ("₦", "ngn"):
        s = s.replace(token, "")
    if s.startswith("n"):
        s = s[1:]
    multiplier = Decimal(1)
    if s.endswith("k"):
        multiplier, s = Decimal(1000), s[:-1]
    elif s.endswith("m"):
        multiplier, s = Decimal(1_000_000), s[:-1]
    if not re.fullmatch(r"-?\d+(\.\d+)?", s):
        raise ValueError(f"Cannot parse amount: {text!r}")
    return (Decimal(s) * multiplier).quantize(Decimal("0.01"))


def to_kobo(amount) -> int:
    """Payment APIs such as Paystack expect amounts in kobo."""
    return int(_to_decimal(amount) * 100)


def from_kobo(kobo: int) -> Decimal:
    return (Decimal(int(kobo)) / 100).quantize(Decimal("0.01"))


def _below_thousand(n: int) -> str:
    words = []
    if n >= 100:
        words.append(f"{ONES[n // 100]} hundred")
        n %= 100
        if n:
            words.append("and")
    if n >= 20:
        words.append(TENS[n // 10] + (f"-{ONES[n % 10]}" if n % 10 else ""))
    elif n or not words:
        words.append(ONES[n])
    return " ".join(words)


def number_to_words(n: int) -> str:
    if n < 0:
        return "minus " + number_to_words(-n)
    if n < 1000:
        return _below_thousand(n)
    parts = []
    for scale, name in SCALES:
        if n >= scale:
            parts.append(f"{number_to_words(n // scale)} {name}")
            n %= scale
    if n:
        parts.append(("and " if n < 100 else "") + _below_thousand(n))
    return ", ".join(parts).replace(", and", " and")


def amount_in_words(amount) -> str:
    """amount_in_words(2550.75) -> 'Two thousand, five hundred and fifty naira, seventy-five kobo only'"""
    value = _to_decimal(amount)
    naira = int(abs(value))
    kobo = int((abs(value) - naira) * 100)
    text = f"{number_to_words(naira)} naira"
    if kobo:
        text += f", {number_to_words(kobo)} kobo"
    text += " only"
    if value < 0:
        text = "minus " + text
    return text[0].upper() + text[1:]
