from payments.storage import InMemoryRepo
from payments.types import Charge


def _percentile(values: list[int], pct: float) -> float:
    """Return the requested percentile of a sorted list of ints."""
    if not values:
        return 0.0
    sorted_vals = sorted(values)
    idx = int(len(sorted_vals) * pct)
    return float(sorted_vals[min(idx, len(sorted_vals) - 1)])


def _group_by_currency(charges: list[Charge]) -> dict[str, list[Charge]]:
    """Group charges by currency code."""
    out: dict[str, list[Charge]] = {}
    for c in charges:
        out.setdefault(c.money.currency, []).append(c)
    return out


def daily_volume_report(repo: InMemoryRepo) -> dict[str, int]:
    """Return total cents charged today, grouped by currency."""
    totals: dict[str, int] = {}
    for c in repo.all():
        totals[c.money.currency] = totals.get(c.money.currency, 0) + c.money.amount_cents
    return totals


def chargeback_rate(repo: InMemoryRepo) -> float:
    """Return chargeback rate as a fraction of total charges."""
    all_charges = repo.all()
    if not all_charges:
        return 0.0
    chargebacks = sum(1 for c in all_charges if c.status == "chargeback")
    return chargebacks / len(all_charges)
