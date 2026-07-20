"""Flags transactions where the IP country differs from the card country."""

from ..models import SignalResult

NAME = "geo_mismatch"


def evaluate(txn, repo, cfg):
    if txn.ip_country == txn.card_country:
        return SignalResult(name=NAME, fired=False)

    strength = 1.0 if txn.ip_country in cfg["high_risk"] else cfg["base_strength"]
    return SignalResult(
        name=NAME,
        fired=True,
        strength=strength,
        detail=f"ip={txn.ip_country} card={txn.card_country}",
    )
