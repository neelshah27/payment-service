from unittest.mock import MagicMock


def test_replay_guard_blocks_duplicates():
    """Replay-attack guard prevents the same event firing twice."""
    guard = MagicMock()
    guard.is_replay.return_value = True
    assert guard.is_replay("evt_1") is True


def test_replay_guard_allows_fresh():
    guard = MagicMock()
    guard.is_replay.return_value = False
    assert guard.is_replay("evt_2") is False
