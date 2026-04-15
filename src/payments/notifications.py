from payments.types import Charge


def render_receipt_email(charge: Charge) -> str:
    return (
        f"Subject: Receipt for {charge.id}\n"
        f"\n"
        f"Customer: {charge.customer_id}\n"
        f"Amount: {charge.money.amount_cents / 100:.2f} {charge.money.currency}\n"
        f"Status: {charge.status}\n"
    )


def render_failed_charge_email(charge: Charge, reason: str) -> str:
    return (
        f"Subject: Charge failed: {charge.id}\n"
        f"\n"
        f"Reason: {reason}\n"
        f"Please update payment details and try again.\n"
    )
