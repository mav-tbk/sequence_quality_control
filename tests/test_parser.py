import src.parser as parser

import pytest

def test_calculate_n_and_gc():
    assert parser.calculate_n_and_gc("ACGT") == (0.5, 0)