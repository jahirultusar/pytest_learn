import pytest
from lib.gratitudes import Gratitudes

@pytest.fixture
def builder():
    return Gratitudes()


def test_check_the_state_of_object(builder):
    """Write a simple test to check the state"""
    assert builder.format() == "Be grateful for: "

def test_multiple_gratitudes(builder):
    """check if this returns joined multiple string"""
    builder.add("Family")
    builder.add("Health")
    assert builder.format() == "Be grateful for: Family, Health"

