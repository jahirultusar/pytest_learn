
from lib.report_length import *

def test_report_length_five_characters_long():
    """returns 5 length character long string"""
    string_length = report_length("abcde")
    assert string_length == "This string was 5 character long."


def test_report_length_nine_characters_long():
    """returns 9 length character long string"""
    string_length = report_length("abcdefghi")
    assert string_length == "This string was 9 character long."
"""returns 5 length character long string"""


def test_report_length_nine_characters_long():
    """returns 26 length character long string"""
    string_length = report_length("abcdefghijklmnopqrstuvwxyz")
    assert string_length == "This string was 26 character long."


