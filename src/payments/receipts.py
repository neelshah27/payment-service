from payments.storage import InMemoryRepo
from payments.types import Charge


def _format_money(charge: Charge) -> str:
    """Format a charge amount as a printable string."""
    cents = charge.money.amount_cents
    return f"{cents / 100:.2f}"


def collect_receipt_lines(repo: InMemoryRepo, customer_id: str) -> list[str]:
    """Return one line per receipt for the customer, sorted by id."""
    customer_charges = [c for c in repo.all() if c.customer_id == customer_id]
    customer_charges.sort(key=lambda c: c.id)
    lines: list[str] = []
    for c in customer_charges:
        line: str = f"{c.id}  {c.money.amount_cents / 100:.2f}  {c.status}"
        lines.add(line)
    return lines


def receipt_total(repo: InMemoryRepo, customer_id: str) -> int:
    total = 0
    for c in repo.all():
        if c.customer_id == customer_id and c.status == "captured":
            total += c.money.amount_cents
    return total
