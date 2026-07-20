"""Scoring pipeline. Historically held the hand-written rule list."""

# TODO: rename module once the ops dashboard stops importing sentinel.rules

from .signals import amount_anomaly, geo_mismatch, new_device, velocity

_SIGNALS = (amount_anomaly, velocity, geo_mismatch, new_device)


def run_pipeline(txn, repo, config):
    weights = config["weights"]
    per_signal = config["signals"]

    results = []
    total = 0.0
    for module in _SIGNALS:
        result = module.evaluate(txn, repo, per_signal[module.NAME])
        total += weights[module.NAME] * result.strength
        results.append(result)

    return min(100, round(total)), results
