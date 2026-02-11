import pytest
from lib.reminder import Reminder

@pytest.fixture
def builder():
    return Reminder("Jay")

def test_reminder(builder):
    """check to see if causes issue"""
    with pytest.raises(Exception) as e:
        builder.remind()
    error_message = str(e.value)
    assert error_message == "No reminder set!"

# def test_reminds_the_user_to_do_a_task():
#     reminder = Reminder("Kay")
#     reminder.remind_me_to("Walk the dog")
#     result = reminder.remind()

#     assert result == "Walk the dog, Kay!"


# def test_reminds_the_user_to_do_a_task():
#     reminder = Reminder("Jay")
#     # reminder.remind_me_to("Walk the dog")
#     result = reminder.remind()

#     assert result == "No reminder set!"

