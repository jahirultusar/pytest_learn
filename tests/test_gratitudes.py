import pytest
from lib.gratitudes import Gratitudes

@pytest.fixture
def builder():
    return Gratitudes

"""
Write a simple test to check the state
"""
def test_check_the_state_of_object(builder):
    assert builder