from payments.notifications import render_failed_charge_email, render_receipt_email
from payments.types import Charge, Money


def test_receipt_includes_amount():
    charge = Charge(id="ch_1", customer_id="cu_1", money=Money(amount_cents=500))
    body = render_receipt_email(charge)
    assert "5.00 USD" in body
    assert "cu_1" in body


def test_failed_email_includes_reason():
    charge = Charge(id="ch_2", customer_id="cu_2", money=Money(amount_cents=100))
    body = render_failed_charge_email(charge, reason="declined")
    assert "declined" in body
