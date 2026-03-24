from payments.fraud import is_high_risk, score_charge
from payments.types import Money


def test_high_amount_flagged():
    assert is_high_risk(Money(amount_cents=2_000_000, currency="USD"), "US") is True


def test_unknown_country_flagged():
    assert is_high_risk(Money(amount_cents=100, currency="USD"), "") is True


def test_score_includes_chargebacks():
    score = score_charge(Money(amount_cents=100, currency="USD"), "US", prior_chargebacks=3)
    assert score >= 40
