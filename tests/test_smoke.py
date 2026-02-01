def test_import():
    import quant_risk_engine
    assert getattr(quant_risk_engine, "__version__", None) == "0.0.0"
