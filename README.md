# sentinel

Transaction fraud scoring for the payments stack.

## Setup

```
pip install -r requirements.txt
```

## Run

```
uvicorn sentinel.app:app --port 8080
```

## Example

```
curl -X POST http://localhost:8080/score \
  -H "Content-Type: application/json" \
  -d '{
    "transaction_id": "txn_9f2c11",
    "customer_id": "cus_7f3a",
    "amount": 44.00,
    "currency": "EUR",
    "timestamp": "2026-07-19T10:15:00Z",
    "merchant_category": "grocery",
    "device_fingerprint": "fp_88aa73e1",
    "ip_country": "DE",
    "card_country": "DE"
  }'
```
