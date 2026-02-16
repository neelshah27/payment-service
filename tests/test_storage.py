from payments.storage import InMemoryRepo
from payments.types import Charge, Money


def test_save_and_get():
    repo = InMemoryRepo()
    c = Charge(id="ch_1", customer_id="cu_1", money=Money(amount_cents=99))
    repo.save(c)
    assert repo.get("ch_1") is c


def test_all_returns_saved():
    repo = InMemoryRepo()
    repo.save(Charge(id="a", customer_id="x", money=Money(amount_cents=1)))
    repo.save(Charge(id="b", customer_id="y", money=Money(amount_cents=2)))
    assert len(repo.all()) == 2
