"""One round of calc 1.51.0's narrowing, worked by hand."""
import math

import worked_calculation as W


def test_the_middle_on_either_side():
    """Below first, then above."""
    assert W.narrowing_ratios([8.0, 1.0, 2.0, 4.0], 2.0) == [
        (math.sqrt(2.0), 1.0), (math.sqrt(8.0), 4.0)]


def test_an_end_has_one_side():
    """The least and the greatest ratio tried, and the only one."""
    assert W.narrowing_ratios([1.0, 4.0], 1.0) == [(2.0, 4.0)]
    assert W.narrowing_ratios([1.0, 4.0], 4.0) == [(2.0, 1.0)]
    assert W.narrowing_ratios([3.0], 3.0) == []


def test_a_ratio_already_priced_is_not_priced_again():
    """Two ratios one bit apart: the middle rounds onto one of them."""
    high = math.nextafter(3.0, 4.0)
    assert W.narrowing_ratios([3.0, high], 3.0) == []
