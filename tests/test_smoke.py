# ci fails when pytest collects no tests, so the template ships one. Replace it with real tests.
import app


def test_app_imports():
    assert app is not None
