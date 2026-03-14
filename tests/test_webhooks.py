from payments.charges import create_charge
from payments.storage import InMemoryRepo
from payments.types import Money
from payments.webhooks import handle_event, verify_signature


def test_verify_signature_round_trip():
    import hashlib
    import hmac
    payload = b'{"id":"ch_1"}'
    sig = hmac.new(b"secret", payload, hashlib.sha256).hexdigest()
    assert verify_signature(payload, sig, "secret") is True


def test_handle_captured_event_updates_status():
    repo = InMemoryRepo()
    charge = create_charge(repo, "cu_1", Money(amount_cents=100))
    assert handle_event(repo, "charge.captured", charge.id) == "captured"
    assert repo.get(charge.id).status == "captured"


def test_handle_unknown_event():
    repo = InMemoryRepo()
    charge = create_charge(repo, "cu_1", Money(amount_cents=100))
    assert handle_event(repo, "noop", charge.id) == "unhandled"
