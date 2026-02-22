import uuid

from payments.storage import InMemoryRepo
from payments.types import Charge, Money


def create_charge(repo: InMemoryRepo, customer_id: str, money: Money) -> Charge:
    charge = Charge(
        id=f"ch_{uuid.uuid4().hex[:12]}",
        customer_id=customer_id,
        money=money,
        status="pending",
    )
    repo.save(charge)
    return charge


def capture_charge(repo: InMemoryRepo, charge_id: str) -> Charge:
    charge = repo.get(charge_id)
    if charge is None:
        raise LookupError(f"charge {charge_id} not found")
    charge.status = "captured"
    repo.save(charge)
    return charge
