"""Nigeria's 36 states and the Federal Capital Territory, with capitals and geopolitical zones."""

from __future__ import annotations

STATES = {
    "Abia": ("Umuahia", "South East"),
    "Adamawa": ("Yola", "North East"),
    "Akwa Ibom": ("Uyo", "South South"),
    "Anambra": ("Awka", "South East"),
    "Bauchi": ("Bauchi", "North East"),
    "Bayelsa": ("Yenagoa", "South South"),
    "Benue": ("Makurdi", "North Central"),
    "Borno": ("Maiduguri", "North East"),
    "Cross River": ("Calabar", "South South"),
    "Delta": ("Asaba", "South South"),
    "Ebonyi": ("Abakaliki", "South East"),
    "Edo": ("Benin City", "South South"),
    "Ekiti": ("Ado Ekiti", "South West"),
    "Enugu": ("Enugu", "South East"),
    "Gombe": ("Gombe", "North East"),
    "Imo": ("Owerri", "South East"),
    "Jigawa": ("Dutse", "North West"),
    "Kaduna": ("Kaduna", "North West"),
    "Kano": ("Kano", "North West"),
    "Katsina": ("Katsina", "North West"),
    "Kebbi": ("Birnin Kebbi", "North West"),
    "Kogi": ("Lokoja", "North Central"),
    "Kwara": ("Ilorin", "North Central"),
    "Lagos": ("Ikeja", "South West"),
    "Nasarawa": ("Lafia", "North Central"),
    "Niger": ("Minna", "North Central"),
    "Ogun": ("Abeokuta", "South West"),
    "Ondo": ("Akure", "South West"),
    "Osun": ("Osogbo", "South West"),
    "Oyo": ("Ibadan", "South West"),
    "Plateau": ("Jos", "North Central"),
    "Rivers": ("Port Harcourt", "South South"),
    "Sokoto": ("Sokoto", "North West"),
    "Taraba": ("Jalingo", "North East"),
    "Yobe": ("Damaturu", "North East"),
    "Zamfara": ("Gusau", "North West"),
    "FCT": ("Abuja", "North Central"),
}

ALIASES = {"abuja": "FCT", "federal capital territory": "FCT", "akwaibom": "Akwa Ibom",
           "crossriver": "Cross River", "nassarawa": "Nasarawa"}

ZONES = sorted({zone for _, zone in STATES.values()})


def _key(name: str) -> str:
    return "".join(ch for ch in name.lower() if ch.isalnum())


_LOOKUP = {_key(s): s for s in STATES} | {_key(a): s for a, s in ALIASES.items()}


def find_state(name: str) -> str | None:
    """Fuzzy tolerant lookup: 'akwa-ibom', 'AKWA IBOM', 'Abuja' and 'Lagos State' all resolve."""
    key = _key(name)
    if key.endswith("state"):
        key = key[:-5]
    return _LOOKUP.get(key)


def capital(state: str) -> str:
    s = find_state(state)
    if not s:
        raise KeyError(f"Unknown state: {state}")
    return STATES[s][0]


def zone(state: str) -> str:
    s = find_state(state)
    if not s:
        raise KeyError(f"Unknown state: {state}")
    return STATES[s][1]


def states_in_zone(zone_name: str) -> list[str]:
    return sorted(s for s, (_, z) in STATES.items() if z.lower() == zone_name.lower())


def all_states(include_fct=True) -> list[str]:
    return sorted(s for s in STATES if include_fct or s != "FCT")
