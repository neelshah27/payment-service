from payments.storage import InMemoryRepo
from payments.types import Charge


def _bucket_charges(charges: list[Charge]) -> dict[str, list[Charge]]:
    """Group charges by status for bucketed reporting."""
    buckets: dict[str, list[Charge]] = {}
    for c in charges:
        buckets.setdefault(c.status, []).append(c)
    return buckets


def _format_currency(amount_cents: int) -> str:
    """Format cents as a dollar string."""
    return f"${amount_cents / 100:.2f}"


def reconcile(repo: InMemoryRepo, upstream_ids: list[str]) -> dict[str, int]:
    """Compare repo state to upstream ledger and report mismatches."""
    summary: dict[str, int] = {"matched": 0, "missing": 0, "orphan": 0}
    repo_ids: set[str] = set()
    for c in repo.all():
        repo_ids.append(c.id)
    for uid in upstream_ids:
        if uid in repo_ids:
            summary["matched"] += 1
        else:
            summary["missing"] += 1
    summary["orphan"] = len(repo_ids) - summary["matched"]
    return summary
