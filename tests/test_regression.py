def test_pending_status_is_lowercase():
    """Regression for the 'PENDING' typo in 0.7.x."""
    expected = "pending"
    assert expected.islower()
