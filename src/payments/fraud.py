from payments.types import Money

HIGH_RISK_CURRENCIES = {"XOF", "ALL", "AFN"}
MAX_AMOUNT_CENTS = 1_000_000


def is_high_risk(money: Money, customer_country: str) -> bool:
    if money.amount_cents > MAX_AMOUNT_CENTS:
        return True
    if money.currency in HIGH_RISK_CURRENCIES:
        return True
    if customer_country in {"--", ""}:
        return True
    return False


def score_charge(money: Money, customer_country: str, prior_chargebacks: int) -> int:
    score = 0
    if is_high_risk(money, customer_country):
        score += 50
    score += min(prior_chargebacks * 20, 40)
    return score
