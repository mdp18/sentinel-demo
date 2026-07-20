from fastapi.testclient import TestClient

from sentinel.app import app

client = TestClient(app)

_PAYLOAD = {
    "transaction_id": "txn_api01",
    "customer_id": "cus_7f3a",
    "amount": 46.20,
    "currency": "EUR",
    "timestamp": "2026-07-19T11:02:00Z",
    "merchant_category": "grocery",
    "device_fingerprint": "fp_88aa73e1",
    "ip_country": "DE",
    "card_country": "DE",
}


def test_normal_transaction_approves():
    resp = client.post("/score", json=_PAYLOAD)
    assert resp.status_code == 200
    body = resp.json()
    assert body["transaction_id"] == "txn_api01"
    assert body["decision"] == "approve"
    assert body["signals"] == []
    assert 0 <= body["score"] <= 100


def test_unknown_customer_from_high_risk_ip_goes_to_review():
    payload = {
        **_PAYLOAD,
        "transaction_id": "txn_api02",
        "customer_id": "cus_00ff",
        "device_fingerprint": "fp_deadbeef",
        "ip_country": "NG",
    }
    resp = client.post("/score", json=payload)
    body = resp.json()
    assert body["decision"] == "review"
    assert "new_device" in body["signals"]
    assert "geo_mismatch" in body["signals"]


def test_stacked_risk_blocks():
    payload = {
        **_PAYLOAD,
        "transaction_id": "txn_api03",
        "customer_id": "cus_c2d4",
        "amount": 3100.00,
        "currency": "GBP",
        "device_fingerprint": "fp_0badc0de",
        "ip_country": "PK",
        "card_country": "GB",
    }
    resp = client.post("/score", json=payload)
    body = resp.json()
    assert body["decision"] == "block"
    assert body["score"] >= 70


def test_invalid_payload_rejected():
    resp = client.post("/score", json={"transaction_id": "txn_api04"})
    assert resp.status_code == 422
