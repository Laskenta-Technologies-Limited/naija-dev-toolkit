"""Quick checks from the terminal.

    python -m naijakit phone 0803 123 4567
    python -m naijakit nuban 0000014579
    python -m naijakit words 2550.75
    python -m naijakit state "akwa-ibom"
"""

import sys

from . import money, nuban, phone, states


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if len(argv) < 2:
        print(__doc__)
        return 1
    cmd, value = argv[0], " ".join(argv[1:])
    if cmd == "phone":
        try:
            print(f"local:         {phone.normalize(value)}")
            print(f"international: {phone.normalize(value, 'international')}")
            print(f"network:       {phone.network(value) or 'unknown'} (original allocation)")
        except phone.InvalidPhoneNumber as exc:
            print(exc)
            return 1
    elif cmd == "nuban":
        matches = nuban.possible_banks(value)
        print("Possible banks:" if matches else "No bank in the list matches this account number.")
        for code, name in matches:
            print(f"  {code}  {name}")
    elif cmd == "words":
        print(money.format_naira(value))
        print(money.amount_in_words(value))
    elif cmd == "state":
        s = states.find_state(value)
        if not s:
            print("Unknown state")
            return 1
        print(f"{s}: capital {states.capital(s)}, {states.zone(s)} zone")
    else:
        print(__doc__)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
