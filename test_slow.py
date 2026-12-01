# test_slow.py
import pytest

@pytest.mark.slow
def test_large_dataset():
    numbers = range(10_000_000)
    assert sum(numbers) == 49_999_995_000_000
