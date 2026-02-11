from lib.add_five import *
from lib.greet import * 
from lib.check_codeword import *

# def test_add_five_returns_eight_for_three():
#     result = add_five(2, 3)

#     assert result == 5

def test_add():
    result = 2 + 2

    assert result == 4


def test_greet_should_return_a_greet_with_name():
    name = greet("Tom")    
    
    assert name == "Hello, Tom"


