# test_markers.py
import pytest

@pytest.mark.skip(reason="not implemented yet")
def test_future_feature():
    assert some_new_function() == True

@pytest.mark.xfail(reason="2.675 has no exact binary float representation")
def test_known_bug():
    assert round(2.675, 2) == 2.68
