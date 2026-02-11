import pytest
from lib.present import Present

"""
check if there is a contents
"""
def test_check_for_contents():
    santa = Present()
    santa.wrap("toy")
    with pytest.raises(Exception) as e:
        santa.wrap("mug")
    error_message = str(e.value)
    assert error_message == "A contents has already been wrapped."

def test_check_for_contents_unwrap():
    santa = Present()
    # santa.wrap(None)
    with pytest.raises(Exception) as e:
        santa.unwrap()
    error_message = str(e.value)
    assert error_message == "No contents have been wrapped."

