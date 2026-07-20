from factories import make_txn

from sentinel import rules
from sentinel.decisions import decide


def test_clean_transaction_scores_low(repo, config):
    score, results = rules.run_pipeline(make_txn(), repo, config)
    assert score < config["thresholds"]["review"]
    assert decide(score, config["thresholds"]) == "approve"
    assert [r.name for r in results if r.fired] == []


def test_stacked_signals_block(repo, config):
    txn = make_txn(
        customer_id="cus_c2d4",
        amount=2400.00,
        currency="GBP",
        device_fingerprint="fp_ffff0000",
        ip_country="NG",
        card_country="GB",
    )
    score, results = rules.run_pipeline(txn, repo, config)
    fired = {r.name for r in results if r.fired}
    assert {"amount_anomaly", "geo_mismatch", "new_device"} <= fired
    assert decide(score, config["thresholds"]) == "block"


def test_moderate_risk_goes_to_review(repo, config):
    txn = make_txn(
        customer_id="cus_9e11",
        amount=195.00,
        currency="BRL",
        device_fingerprint="fp_31337abc",
        ip_country="RU",
        card_country="BR",
    )
    score, _ = rules.run_pipeline(txn, repo, config)
    assert decide(score, config["thresholds"]) == "review"
