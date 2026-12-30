"""The part of the house style that a program settles: a date is written day first, 6 March and not March 6."""
import pytest
from house_style import day_first


@pytest.mark.parametrize("written, turned", [
    pytest.param("On March 4 the port shut.", "On 4 March the port shut.", id="one day"),
    pytest.param("By March 06, 2031 the port was open.", "By 6 March 2031 the port was open.",
                 id="a day with a nought before it, and a year"),
    pytest.param("The strike of March 6-8 at the port", "The strike of 6-8 March at the port", id="a span of days"),
    pytest.param("It ran from March 6 to 8, 2031.", "It ran from 6 to 8 March 2031.", id="a span with a year"),
    pytest.param("The port shut on March 6 and 8.", "The port shut on 6 and 8 March.", id="two days"),
    pytest.param("The port shut on March 6 and 8, 2031 by order", "The port shut on 6 and 8 March 2031 by order",
                 id="two days with a year"),
    pytest.param("the March 9 fire", "the 9 March fire", id="a date after the word the that is no name"),
])
def test_a_date_is_turned_day_first(written, turned):
    """Single days, spans and pairs of days, with a year or without."""
    assert day_first(written) == turned


@pytest.mark.parametrize("written", [
    pytest.param("On March 6 and 8 silos burned.", id="two numbers, and the second may count something"),
    pytest.param("It began on March 6th.", id="a day written as 6th"),
    pytest.param("The strike of March 6-8th", id="a span that ends in 8th"),
    pytest.param("From March 6 to 8th, at the port", id="a span in words that ends in 8th"),
    pytest.param("In the plan March 6-2026", id="a number that is no span of days"),
    pytest.param("the March 9 Committee met", id="a date inside a name"),
    pytest.param("“March 6” was the headline", id="a date inside a quotation"),
    pytest.param('"March 6" was the headline', id="a date inside plain quotation marks"),
    pytest.param("March 45 is no day", id="a day that does not exist"),
    pytest.param("March 8-6 is no span", id="a span that runs backwards"),
])
def test_a_date_that_may_be_something_else_is_left_alone(written):
    """Where a program cannot be sure of the date, or the words are somebody's own, nothing is changed."""
    assert day_first(written) == written
