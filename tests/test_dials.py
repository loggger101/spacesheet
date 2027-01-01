"""The table of every Stage 4 setting: a value is never a blank cell."""
import verification_sheet as V


def shown(value):
    """What the table prints for a value, without the mark around it."""
    return V.re.sub(r"<[^>]+>", "", V.dial_value(value))


def test_empty_text_is_called_empty():
    """`hub_results` is "" unless a run is given other results to start from."""
    assert shown("") == "&quot;&quot; (empty)"


def test_other_values_are_printed_as_they_are():
    """Zero and False are values, not missing ones."""
    assert [shown(v) for v in (False, 0, 0.5, "cislunar")] == ["False", "0", "0.5", "cislunar"]
