from collections import defaultdict


class HistoryRepository:
    """In-memory stand-in for the customer history store."""

    # TODO: swap for the shared feature store once FIN-1042 lands

    def __init__(self):
        self._txns = defaultdict(list)
        self._devices = defaultdict(set)

    def record(self, txn):
        self._txns[txn.customer_id].append(txn)
        self._devices[txn.customer_id].add(txn.device_fingerprint)

    def transactions_for(self, customer_id):
        return list(self._txns.get(customer_id, ()))

    def known_devices(self, customer_id):
        return set(self._devices.get(customer_id, ()))
