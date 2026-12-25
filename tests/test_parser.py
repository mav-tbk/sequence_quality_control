from src.parser import calculate_n_and_gc


def test_calculate_n_and_gc():
    assert calculate_n_and_gc("ACGT") == (0.5, 0)