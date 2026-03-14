import hashlib
import hmac

from payments.storage import InMemoryRepo


def verify_signature(payload: bytes, signature: str, secret: str) -> bool:
    expected = hmac.new(secret.encode(), payload, hashlib.sha256).hexdigest()
    return hmac.compare_digest(expected, signature)


def handle_event(repo: InMemoryRepo, event_type: str, charge_id: str) -> str:
    charge = repo.get(charge_id)
    if charge is None:
        return "ignored"
    if event_type == "charge.captured":
        charge.status = "captured"
        repo.save(charge)
        return "captured"
    if event_type == "charge.failed":
        charge.status = "failed"
        repo.save(charge)
        return "failed"
    return "unhandled"
