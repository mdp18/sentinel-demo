from factories import make_txn

from sentinel.signals import geo_mismatch


def test_matching_countries_do_not_fire(config):
    result = geo_mismatch.evaluate(make_txn(), None, config["signals"]["geo_mismatch"])
    assert not result.fired


def test_mismatch_fires_at_base_strength(config):
    cfg = config["signals"]["geo_mismatch"]
    result = geo_mismatch.evaluate(make_txn(ip_country="FR"), None, cfg)
    assert result.fired
    assert result.strength == cfg["base_strength"]


def test_high_risk_ip_country_fires_at_full_strength(config):
    result = geo_mismatch.evaluate(make_txn(ip_country="NG"), None, config["signals"]["geo_mismatch"])
    assert result.fired
    assert result.strength == 1.0
