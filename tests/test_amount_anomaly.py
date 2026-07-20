from factories import make_txn

from sentinel.signals import amount_anomaly


def test_normal_spend_does_not_fire(repo, config):
    result = amount_anomaly.evaluate(make_txn(amount=100.00), repo, config["signals"]["amount_anomaly"])
    assert not result.fired
    assert result.strength == 0.0


def test_spend_far_above_trailing_average_fires(repo, config):
    result = amount_anomaly.evaluate(make_txn(amount=400.00), repo, config["signals"]["amount_anomaly"])
    assert result.fired
    assert result.strength == 1.0


def test_thin_history_does_not_fire(repo, config):
    txn = make_txn(customer_id="cus_ff01", amount=9500.00, device_fingerprint="fp_00000000")
    result = amount_anomaly.evaluate(txn, repo, config["signals"]["amount_anomaly"])
    assert not result.fired
