"""Flags bursts of activity from a single customer."""

from ..models import SignalResult

NAME = "velocity"


def evaluate(txn, repo, cfg):
    window = cfg["window_minutes"]
    limit = cfg["max_transactions"]

    recent = 0
    for prior in repo.transactions_for(txn.customer_id):
        elapsed = (txn.timestamp - prior.timestamp).total_seconds()
        if 0 <= elapsed <= window:
            recent += 1

    if recent < limit:
        return SignalResult(name=NAME, fired=False)

    return SignalResult(
        name=NAME,
        fired=True,
        strength=min(1.0, recent / (limit * 2)),
        detail=f"{recent} transactions in the last {window} minutes",
    )
