from sentinel.models import Transaction

_BASE = {
    "transaction_id": "txn_t001",
    "customer_id": "cus_7f3a",
    "amount": 44.00,
    "currency": "EUR",
    "timestamp": "2026-07-19T10:15:00+00:00",
    "merchant_category": "grocery",
    "device_fingerprint": "fp_88aa73e1",
    "ip_country": "DE",
    "card_country": "DE",
}


def make_txn(**overrides):
    return Transaction(**{**_BASE, **overrides})
