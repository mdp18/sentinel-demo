"""Flags spend far above a customer's trailing average."""

from ..models import SignalResult

NAME = "amount_anomaly"


def evaluate(txn, repo, cfg):
    prior = repo.transactions_for(txn.customer_id)
    if len(prior) < cfg["min_history"]:
        return SignalResult(name=NAME, fired=False)

    # TODO: normalize currencies before averaging (FIN-812)
    trailing_avg = sum(t.amount for t in prior) / len(prior)
    ceiling = trailing_avg * cfg["multiplier"]
    if txn.amount <= ceiling:
        return SignalResult(name=NAME, fired=False)

    return SignalResult(
        name=NAME,
        fired=True,
        strength=min(1.0, txn.amount / (ceiling * 2)),
        detail=f"amount {txn.amount:.2f} vs trailing avg {trailing_avg:.2f}",
    )
