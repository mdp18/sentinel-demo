from ..models import SignalResult

NAME = "new_device"


def evaluate(txn, repo, cfg):
    if txn.device_fingerprint in repo.known_devices(txn.customer_id):
        return SignalResult(name=NAME, fired=False)

    return SignalResult(
        name=NAME,
        fired=True,
        strength=cfg.get("strength", 1.0),
        detail="first-seen device fingerprint",
    )
