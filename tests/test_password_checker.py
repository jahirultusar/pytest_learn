import pytest
from lib.password_checker import PasswordChecker

"""
Test to check password is long enough
"""

def test_password_longer_than_8():
    tester = PasswordChecker()
    # with pytest.raises(Exception, match="Invalid password, must be 8+ characters."):
    #     tester.check("12345678")
    assert tester.check("12345678") is True

def test_password_not_longer_than_8():
    tester = PasswordChecker()
    with pytest.raises(Exception, match="Invalid password, must be 8\+ characters."):
        tester.check("1234567")