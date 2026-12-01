from models import ServiceError


class ReconciliationService:
    def __init__(self) -> None:
        pass

    def register_invoices(self, invoices: list[str]) -> tuple[int, dict]:
        raise NotImplementedError("Implement atomic invoice batch registration")

    def reconcile_payment(
        self, payment: str, forgiveness: int = 0, key: str | None = None
    ) -> tuple[int, dict]:
        raise NotImplementedError(
            "Implement tiered payment reconciliation and idempotency"
        )

    def list_invoices(self) -> tuple[int, list[dict]]:
        raise NotImplementedError("Implement deterministic invoice listing")

    def reconcile_batch(self, payments: list[dict]) -> tuple[int, dict]:
        raise NotImplementedError
