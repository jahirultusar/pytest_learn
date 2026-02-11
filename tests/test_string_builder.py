import pytest
from lib.string_builder import StringBuilder


"""
This test will check if empty string has been initiated
"""
def test_if_string_is_initiated():
    initiate = StringBuilder()
    empty_string = ""
    output = initiate.output()
    assert output == empty_string
     

"""
This test will chec if it can add multiple string
"""
def test_adding_multiple_strings():
    adding = StringBuilder()
    adding.add("Hello, ")
    adding.add("world!")
    output = adding.output()
    length = adding.size()
    assert length == 13
    assert output == "Hello, world!"

@pytest.fixture
def builder():
    return StringBuilder()

# def test_checking_other_data_type(builder):
#     # testing int
#     with pytest.raises(TypeError):
#         builder.add(100)


def test_checking_other_data_type(builder):
    # testing int
    builder.add(100)
    assert builder.output() == '100'
    assert builder.size() == 3

def test_if_clear_method_works(builder):
    builder.add("jay")
    builder.clear()

def test_if_text_longer_than_100(builder):
    # checking the length
    with pytest.raises(ValueError, match="Text is too long!"):
        builder.add("a" * 101)
        