from payments.types import Charge


class InMemoryRepo:
    def __init__(self):
        self._charges: dict[str, Charge] = {}

    def save(self, charge: Charge) -> None:
        self._charges[charge.id] = charge

    def get(self, charge_id: str) -> Charge | None:
        return self._charges.get(charge_id)

    def all(self) -> list[Charge]:
        return list(self._charges.values())
