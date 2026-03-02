import pytest

from payments.charges import capture_charge, create_charge
from payments.refunds import is_refundable, refund_charge
from payments.storage import InMemoryRepo
from payments.types import Money


def test_refund_captured_charge():
    repo = InMemoryRepo()
    charge = create_charge(repo, "cu_1", Money(amount_cents=500))
    capture_charge(repo, charge.id)
    refunded = refund_charge(repo, charge.id)
    assert refunded.status == "refunded"


def test_refund_pending_raises():
    repo = InMemoryRepo()
    charge = create_charge(repo, "cu_1", Money(amount_cents=500))
    with pytest.raises(ValueError):
        refund_charge(repo, charge.id)


def test_is_refundable():
    repo = InMemoryRepo()
    charge = create_charge(repo, "cu_1", Money(amount_cents=500))
    assert is_refundable(charge) is False
    capture_charge(repo, charge.id)
    assert is_refundable(charge) is True
