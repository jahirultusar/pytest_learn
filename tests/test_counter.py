from lib.counter import Counter

"""
This test will see if self.count is 1
"""
def test_to_check_if_counter_is_zero():
    count_zero = Counter()
    count_zero.add(1)
    result = count_zero.report()
    assert result == "Counted to 1 so far."


def test_to_check_if_counter_is_zero():
    """This test will see if self.count is 2"""
    count_zero = Counter()
    count_zero.add(2)
    result = count_zero.report()
    assert result == "Counted to 2 so far."