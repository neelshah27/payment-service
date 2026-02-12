from dataclasses import dataclass


@dataclass
class Money:
    amount_cents: int
    currency: str = "USD"


@dataclass
class Charge:
    id: str
    customer_id: str
    money: Money
    status: str = "pending"
