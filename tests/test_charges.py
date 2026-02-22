import pytest

from payments.charges import capture_charge, create_charge
from payments.storage import InMemoryRepo
from payments.types import Money


def test_create_charge_assigns_id_and_pending_status():
    repo = InMemoryRepo()
    charge = create_charge(repo, "cu_1", Money(amount_cents=500))
    assert charge.id.startswith("ch_")
    assert charge.status == "pending"


def test_capture_charge_updates_status():
    repo = InMemoryRepo()
    charge = create_charge(repo, "cu_1", Money(amount_cents=500))
    captured = capture_charge(repo, charge.id)
    assert captured.status == "captured"


def test_capture_missing_charge_raises():
    repo = InMemoryRepo()
    with pytest.raises(LookupError):
        capture_charge(repo, "missing")
