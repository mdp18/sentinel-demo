"""Seed history used for local runs and tests."""

from .models import Transaction
from .repository import HistoryRepository

_ROWS = [
    # customer, txn, amount, currency, timestamp, category, device, ip, card
    ("cus_1a9f", "txn_a001", 62.10, "USD", "2026-06-21T13:04:11+00:00", "grocery", "fp_04d1c9aa", "US", "US"),
    ("cus_1a9f", "txn_a002", 48.75, "USD", "2026-06-24T18:32:40+00:00", "restaurants", "fp_04d1c9aa", "US", "US"),
    ("cus_1a9f", "txn_a003", 71.30, "USD", "2026-06-29T09:15:02+00:00", "fuel", "fp_04d1c9aa", "US", "US"),
    ("cus_1a9f", "txn_a004", 55.20, "USD", "2026-07-03T20:47:55+00:00", "grocery", "fp_04d1c9aa", "US", "US"),
    ("cus_1a9f", "txn_a005", 66.40, "USD", "2026-07-09T12:01:19+00:00", "electronics", "fp_04d1c9aa", "US", "US"),
    ("cus_1a9f", "txn_a006", 58.90, "USD", "2026-07-15T16:22:08+00:00", "grocery", "fp_04d1c9aa", "US", "US"),
    ("cus_7f3a", "txn_b001", 41.20, "EUR", "2026-06-20T08:11:34+00:00", "grocery", "fp_88aa73e1", "DE", "DE"),
    ("cus_7f3a", "txn_b002", 47.85, "EUR", "2026-06-26T19:03:50+00:00", "restaurants", "fp_88aa73e1", "DE", "DE"),
    ("cus_7f3a", "txn_b003", 39.99, "EUR", "2026-07-01T10:44:27+00:00", "pharmacy", "fp_88aa73e1", "DE", "DE"),
    ("cus_7f3a", "txn_b004", 52.30, "EUR", "2026-07-08T14:29:03+00:00", "grocery", "fp_88aa73e1", "DE", "DE"),
    ("cus_7f3a", "txn_b005", 44.10, "EUR", "2026-07-14T17:56:41+00:00", "transit", "fp_88aa73e1", "DE", "DE"),
    ("cus_c2d4", "txn_c001", 132.50, "GBP", "2026-06-22T11:38:12+00:00", "travel", "fp_5e0b2f77", "GB", "GB"),
    ("cus_c2d4", "txn_c002", 98.20, "GBP", "2026-06-27T21:14:45+00:00", "restaurants", "fp_5e0b2f77", "GB", "GB"),
    ("cus_c2d4", "txn_c003", 145.00, "GBP", "2026-07-02T07:52:30+00:00", "electronics", "fp_c31d908b", "GB", "GB"),
    ("cus_c2d4", "txn_c004", 110.75, "GBP", "2026-07-06T15:07:58+00:00", "travel", "fp_5e0b2f77", "GB", "GB"),
    ("cus_c2d4", "txn_c005", 89.60, "GBP", "2026-07-11T18:41:22+00:00", "grocery", "fp_c31d908b", "GB", "GB"),
    ("cus_c2d4", "txn_c006", 141.30, "GBP", "2026-07-16T09:26:17+00:00", "electronics", "fp_5e0b2f77", "GB", "GB"),
    ("cus_9e11", "txn_d001", 187.40, "BRL", "2026-06-25T14:19:36+00:00", "grocery", "fp_7a4f11d2", "BR", "BR"),
    ("cus_9e11", "txn_d002", 224.90, "BRL", "2026-07-01T19:55:08+00:00", "electronics", "fp_7a4f11d2", "BR", "BR"),
    ("cus_9e11", "txn_d003", 176.15, "BRL", "2026-07-07T12:33:51+00:00", "fuel", "fp_7a4f11d2", "BR", "BR"),
    ("cus_9e11", "txn_d004", 209.80, "BRL", "2026-07-13T16:08:44+00:00", "restaurants", "fp_7a4f11d2", "BR", "BR"),
]


def seed_repository():
    repo = HistoryRepository()
    for customer, txn_id, amount, currency, ts, category, device, ip, card in _ROWS:
        repo.record(
            Transaction(
                transaction_id=txn_id,
                customer_id=customer,
                amount=amount,
                currency=currency,
                timestamp=ts,
                merchant_category=category,
                device_fingerprint=device,
                ip_country=ip,
                card_country=card,
            )
        )
    return repo
