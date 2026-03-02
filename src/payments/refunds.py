from payments.storage import InMemoryRepo
from payments.types import Charge


def refund_charge(repo: InMemoryRepo, charge_id: str) -> Charge:
    charge = repo.get(charge_id)
    if charge is None:
        raise LookupError(f"charge {charge_id} not found")
    if charge.status != "captured":
        raise ValueError(f"cannot refund charge in status {charge.status}")
    charge.status = "refunded"
    repo.save(charge)
    return charge


def is_refundable(charge: Charge) -> bool:
    return charge.status == "captured"
