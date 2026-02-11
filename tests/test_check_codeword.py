from lib.check_codeword import *



def test_check_codward_if_its_correct():
    """if the codeward is 'horse' returns, 'Correct, Come in."""
    result = check_codeword("horse")
    assert result == "Correct! Come in."

def test_check_codeword_if_its_wrong():
    """if the codeward is wrong returns, 'WRONG!'"""
    result = check_codeword("bingop")
    assert result == "WRONG!"

def test_check_codeword_if_it_has_h_and_e():
    """if the codeward has h & e at beging and end then returns, 
    'Close, but nope.'"""
    result = check_codeword("home")
    assert result == "Close, but nope."