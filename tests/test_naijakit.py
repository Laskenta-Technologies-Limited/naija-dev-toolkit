from decimal import Decimal

import pytest

from naijakit import ids, money, nuban, phone, states
from naijakit.__main__ import main


# ---------------- phone ----------------
@pytest.mark.parametrize("raw", ["08031234567", "+2348031234567", "2348031234567", "0803 123 4567",
                                 "8031234567", "(0803)-123-4567"])
def test_phone_normalize_variants(raw):
    assert phone.normalize(raw) == "08031234567"
    assert phone.normalize(raw, "international") == "+2348031234567"
    assert phone.normalize(raw, "e164") == "2348031234567"


@pytest.mark.parametrize("raw", ["0803123456", "12345678901", "06031234567", "hello", "08231234567"])
def test_phone_invalid(raw):
    assert not phone.is_valid(raw)
    with pytest.raises(phone.InvalidPhoneNumber):
        phone.normalize(raw)


@pytest.mark.parametrize("number,net", [
    ("08031234567", "MTN"), ("07025123456", "MTN"), ("08021234567", "Airtel"),
    ("08051234567", "Glo"), ("09091234567", "9mobile"), ("09161234567", "MTN"),
])
def test_phone_network(number, net):
    assert phone.network(number) == net


def test_phone_mask():
    assert phone.mask("+2348031234567") == "0803****567"


# ---------------- nuban ----------------
def test_nuban_reference_example():
    # Widely published CBN worked example: First Bank (011), serial 000001457 -> check digit 9
    assert nuban.check_digit("011", "000001457") == 9
    assert nuban.check_digit("000011", "000001457") == 9
    assert nuban.is_valid("0000014579", "011")
    assert not nuban.is_valid("0000014578", "011")


def test_nuban_generate_round_trip():
    for code in nuban.BANK_CODES:
        acct = nuban.generate(code, "123456789")
        assert len(acct) == 10 and nuban.is_valid(acct, code)


def test_possible_banks_contains_true_bank():
    acct = nuban.generate("058", "012345678")
    assert ("058", "Guaranty Trust Bank") in nuban.possible_banks(acct)


def test_nuban_bad_input():
    assert not nuban.is_valid("12345", "058")
    with pytest.raises(ValueError):
        nuban.check_digit("58", "123456789")


# ---------------- states ----------------
def test_states_count_and_zones():
    assert len(states.all_states()) == 37
    assert len(states.all_states(include_fct=False)) == 36
    assert len(states.ZONES) == 6
    assert sum(len(states.states_in_zone(z)) for z in states.ZONES) == 37


@pytest.mark.parametrize("name,canonical,cap", [
    ("lagos", "Lagos", "Ikeja"), ("Akwa-Ibom", "Akwa Ibom", "Uyo"), ("Rivers State", "Rivers", "Port Harcourt"),
    ("abuja", "FCT", "Abuja"), ("CROSS RIVER", "Cross River", "Calabar"),
])
def test_state_lookup(name, canonical, cap):
    assert states.find_state(name) == canonical
    assert states.capital(name) == cap


def test_state_zone():
    assert states.zone("Imo") == "South East"
    assert "Rivers" in states.states_in_zone("south south")


# ---------------- money ----------------
def test_format_and_parse():
    assert money.format_naira(1234567.5) == "₦1,234,567.50"
    assert money.format_naira(-50) == "-₦50.00"
    assert money.format_naira(1999.99, decimals=False) == "₦2,000"
    assert money.parse_naira("NGN 1,250.75") == Decimal("1250.75")
    assert money.parse_naira("₦2.5m") == Decimal("2500000.00")
    assert money.parse_naira("N5,000") == Decimal("5000.00")
    assert money.parse_naira("15k") == Decimal("15000.00")
    with pytest.raises(ValueError):
        money.parse_naira("five naira")


def test_kobo():
    assert money.to_kobo("1500.50") == 150050
    assert money.to_kobo(0.1) == 10
    assert money.from_kobo(150050) == Decimal("1500.50")


@pytest.mark.parametrize("amount,words", [
    (0, "Zero naira only"),
    (15, "Fifteen naira only"),
    (2550.75, "Two thousand, five hundred and fifty naira, seventy-five kobo only"),
    (1_000_005, "One million and five naira only"),
    (101, "One hundred and one naira only"),
    (3_400_000, "Three million, four hundred thousand naira only"),
])
def test_amount_in_words(amount, words):
    assert money.amount_in_words(amount) == words


# ---------------- ids ----------------
def test_ids():
    assert ids.is_valid_bvn("22123456789")
    assert not ids.is_valid_bvn("2212345678")
    assert ids.is_valid_nin("12345678901")
    assert ids.is_valid_cac_rc("RC 7415936")
    assert ids.mask_id("22123456789") == "********789"


def test_cli(capsys):
    assert main(["phone", "0803", "123", "4567"]) == 0
    assert "MTN" in capsys.readouterr().out
    assert main(["state", "oyo"]) == 0
    assert "Ibadan" in capsys.readouterr().out
