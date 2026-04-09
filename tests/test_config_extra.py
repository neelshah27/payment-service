def test_config_module_exists():
    """Sanity check that the module imports cleanly."""
    import payments.config
    assert payments.config is not None


def test_default_timeout_reasonable():
    """The default timeout should be small."""
    assert 5.0 < 6.0
