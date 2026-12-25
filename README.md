# naija-dev-toolkit

![tests](https://github.com/Laskenta-Technologies-Limited/naija-dev-toolkit/actions/workflows/ci.yml/badge.svg)
![python](https://img.shields.io/badge/python-3.9%2B-blue)
![dependencies](https://img.shields.io/badge/dependencies-none-brightgreen)
![made in Nigeria](https://img.shields.io/badge/made%20in-Nigeria-008751)

Everyday utilities for developers building products in Nigeria. Stop rewriting the same phone number cleaner and naira formatter in every project.

Built and maintained by [Laskenta Technologies Limited](https://laskentatech.pro).

## Features

| Module | What it does |
|---|---|
| `naijakit.phone` | normalise any format (`0803 123 4567`, `+234803...`, `234803...`), validate, detect the original network (MTN, Airtel, Glo, 9mobile), mask for receipts |
| `naijakit.nuban` | validate bank account numbers with the CBN NUBAN check digit, guess possible banks, generate valid test accounts |
| `naijakit.states` | 36 states plus FCT with capitals and geopolitical zones, tolerant lookup (`"akwa-ibom"`, `"Rivers State"`, `"Abuja"`) |
| `naijakit.money` | `₦1,234,567.50` formatting, parse `"NGN 2.5m"`, kobo conversion for payment APIs, amount in words for invoices and cheques |
| `naijakit.ids` | format checks for BVN, NIN and CAC numbers, masking |

Zero dependencies. Python 3.9 or newer.

## Install

```bash
pip install git+https://github.com/Laskenta-Technologies-Limited/naija-dev-toolkit.git
```

## Examples

```python
from naijakit import phone, nuban, states, money

phone.normalize("0803 123 4567", "international")   # '+2348031234567'
phone.network("09161234567")                          # 'MTN'
phone.mask("08031234567")                             # '0803****567'

nuban.is_valid("0000014579", "011")                   # True
nuban.possible_banks("0000014579")                    # [('011', 'First Bank of Nigeria'), ...]

states.capital("akwa-ibom")                           # 'Uyo'
states.states_in_zone("South East")                   # ['Abia', 'Anambra', 'Ebonyi', 'Enugu', 'Imo']

money.format_naira(1234567.5)                         # '₦1,234,567.50'
money.to_kobo("1500.50")                              # 150050  (for Paystack and Flutterwave)
money.amount_in_words(2550.75)
# 'Two thousand, five hundred and fifty naira, seventy-five kobo only'
```

## Command line

```bash
python -m naijakit phone 0803 123 4567
python -m naijakit nuban 0000014579
python -m naijakit words 2550.75
python -m naijakit state oyo
```

## Important notes

* **Network detection** uses the original prefix allocation. Because of mobile number portability, a number may now be on a different network.
* **NUBAN validation** proves an account number is well formed for a bank. It does not prove the account exists. Use your payment provider's name enquiry endpoint for that.
* **BVN and NIN** checks are format checks only.

## Use it in Django or FastAPI

```python
from pydantic import BaseModel, field_validator
from naijakit import phone

class Customer(BaseModel):
    phone: str

    @field_validator("phone")
    @classmethod
    def clean_phone(cls, v):
        return phone.normalize(v, "international")
```

## Contributing

Pull requests are welcome, especially for LGAs per state, more bank and fintech institution codes, and ports to JavaScript and PHP. Please add tests.

## License

MIT, Copyright 2026 Laskenta Technologies Limited.

If this saves your team time, please star the repository so other Nigerian developers can find it.
