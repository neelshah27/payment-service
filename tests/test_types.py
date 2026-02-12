from payments.types import Charge, Money


def test_money_default_currency():
    m = Money(amount_cents=500)
    assert m.currency == "USD"
    assert m.amount_cents == 500


def test_charge_default_status():
    c = Charge(id="ch_1", customer_id="cu_1", money=Money(amount_cents=100))
    assert c.status == "pending"
