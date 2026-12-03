"""The grader: every field type, its tolerances, and the all-fields-right rule."""

import math

from grade import grade, norm


def key(*fields):
    return {"fields": list(fields)}


def field(name, kind, truth, **extra):
    return {"name": name, "type": kind, "truth": truth, **extra}


def passes(spec, value) -> bool:
    return grade(key(spec), {spec["name"]: value})["passed"]


def test_money_is_right_to_the_cent():
    spec = field("total", "money", 100.00)
    assert passes(spec, 100.00)
    assert passes(spec, 100.01)
    assert passes(spec, 99.995)
    assert not passes(spec, 100.02)
    assert passes(spec, "$100.00")
    assert passes(field("total", "money", 1234.5), "1,234.50")


def test_money_tolerance_can_be_set_by_the_key():
    assert passes(field("total", "money", 100.0, tol=0.5), 100.4)
    assert not passes(field("total", "money", 100.0, tol=0.5), 100.6)


def test_int_is_exact():
    spec = field("orders", "int", 491)
    assert passes(spec, 491)
    assert passes(spec, 491.0)
    assert passes(spec, "491")
    assert not passes(spec, 490)
    assert not passes(spec, 491.5)
    assert not passes(spec, True)


def test_percent_is_right_to_a_hundredth_of_a_point():
    spec = field("share", "percent", 12.34)
    assert passes(spec, 12.345)
    assert passes(spec, "12.34%")
    assert not passes(spec, 12.36)
    assert not passes(spec, 0.1234)


def test_number_defaults_to_a_tiny_tolerance():
    spec = field("rate", "number", 0.123456)
    assert passes(spec, 0.1234565)
    assert not passes(spec, 0.12346)


def test_non_finite_numbers_never_pass():
    for kind in ("money", "number", "percent", "int"):
        spec = field("x", kind, 1)
        assert not passes(spec, math.nan)
        assert not passes(spec, math.inf)


def test_strings_ignore_case_spacing_and_typography():
    spec = field("reason", "string", "Customer's parcel – lost")
    assert passes(spec, "customer’s   PARCEL - lost")
    assert passes(spec, "Customer's parcel — lost")
    assert not passes(spec, "Customer parcel lost")
    assert norm("  A  b ") == "a b"


def test_dates_are_exact():
    spec = field("day", "date", "2026-11-03")
    assert passes(spec, "2026-11-03")
    assert not passes(spec, "2026-11-04")


def test_sets_ignore_order_and_reject_duplicates():
    spec = field("skus", "set", ["A-1", "b-2"])
    assert passes(spec, ["B-2", "a-1"])
    assert not passes(spec, ["A-1"])
    assert not passes(spec, ["A-1", "B-2", "b-2"])
    assert not passes(spec, "A-1, B-2")


def test_lists_keep_order_and_use_the_value_type():
    spec = field("monthly", "list", [10.0, 20.0], value_type="money")
    assert passes(spec, [10.004, 19.996])
    assert not passes(spec, [20.0, 10.0])
    assert not passes(spec, [10.0])


def test_maps_need_exactly_the_keys():
    spec = field("tax", "map", {"CA": 12.5, "TX": 3.0}, value_type="money")
    assert passes(spec, {"ca": 12.5, "tx": 3.004})
    assert not passes(spec, {"CA": 12.5})
    assert not passes(spec, {"CA": 12.5, "TX": 3.0, "NY": 0.0})
    assert not passes(spec, {"CA": 12.6, "TX": 3.0})


def test_a_second_defensible_reading_is_accepted():
    spec = field("gross", "money", 100.0, also_accept=[105.5])
    assert passes(spec, 105.5)
    assert not passes(spec, 103.0)


def test_a_run_passes_only_if_every_field_is_right():
    k = key(field("orders", "int", 3), field("total", "money", 9.99))
    both = grade(k, {"orders": 3, "total": 9.99})
    one = grade(k, {"orders": 3, "total": 9.0})
    assert both["passed"] and both["score"] == 1.0
    assert not one["passed"] and one["right"] == 1 and one["of"] == 2 and one["score"] == 0.5


def test_field_names_ignore_case_and_missing_fields_are_wrong():
    k = key(field("Orders", "int", 3), field("total", "money", 9.99))
    graded = grade(k, {"orders": 3})
    assert graded["right"] == 1 and not graded["passed"]


def test_an_answer_that_is_not_an_object_scores_zero():
    k = key(field("orders", "int", 3))
    for answer in (None, [], "3", 3):
        assert grade(k, answer)["right"] == 0


def test_an_unknown_field_type_counts_as_wrong():
    assert not passes(field("x", "mystery", 1), 1)


# ---------------------------------------------------------------- joint readings

TAX = key(field("tax_tx", "money", 3402.23), field("tax_ga", "money", 1115.23),
          field("tax_total", "money", 4517.46, also_accept=[4520.0]))


def with_readings(base, *readings):
    return {**base, "readings": list(readings)}


def reading(name, **moved):
    return {"name": name, "reason": "a second defensible reading", "fields": moved}


def test_the_grader_reports_its_fields():
    graded = grade(TAX, {"tax_tx": 3402.23, "tax_ga": 1115.23, "tax_total": 4517.46})
    assert set(graded) == {"passed", "score", "right", "of", "detail"}
    assert graded["detail"][0] == {"field": "tax_tx", "ok": True, "got": 3402.23, "truth": 3402.23}


def test_a_joint_reading_passes_as_a_whole_and_is_named():
    k = with_readings(TAX, reading("lenient", tax_tx=3408.75, tax_total=4523.98))
    truth = grade(k, {"tax_tx": 3402.23, "tax_ga": 1115.23, "tax_total": 4517.46})
    assert truth["passed"] and "reading" not in truth and "mixed_readings" not in truth
    lenient = grade(k, {"tax_tx": 3408.75, "tax_ga": 1115.23, "tax_total": 4523.98})
    assert lenient["passed"] and lenient["reading"] == "lenient" and lenient["score"] == 1.0


def test_half_a_reading_fails_even_though_every_field_scores():
    k = with_readings(TAX, reading("lenient", tax_tx=3408.75, tax_total=4523.98))
    mixed = grade(k, {"tax_tx": 3408.75, "tax_ga": 1115.23, "tax_total": 4517.46})
    assert not mixed["passed"]
    assert mixed["right"] == mixed["of"] == 3 and mixed["score"] == 1.0  # each field matches some reading
    assert mixed["mixed_readings"] == ["lenient"]


def test_two_readings_cannot_be_mixed_unless_the_key_lists_the_combination():
    a, b = reading("a", tax_tx=3408.75), reading("b", tax_ga=1110.0)
    answer = {"tax_tx": 3408.75, "tax_ga": 1110.0, "tax_total": 4517.46}
    assert not grade(with_readings(TAX, a, b), answer)["passed"]
    both = grade(with_readings(TAX, a, b, reading("a+b", tax_tx=3408.75, tax_ga=1110.0)), answer)
    assert both["passed"] and both["reading"] == "a+b"
    assert grade(with_readings(TAX, a, b), {**answer, "tax_ga": 1115.23})["reading"] == "a"


def test_a_field_outside_the_reading_may_take_its_own_also_accept_value():
    k = with_readings(TAX, reading("lenient", tax_tx=3408.75))
    graded = grade(k, {"tax_tx": 3408.75, "tax_ga": 1115.23, "tax_total": 4520.0})
    assert graded["passed"] and graded["reading"] == "lenient"


def test_a_field_inside_a_reading_must_take_the_reading_value():
    k = with_readings(TAX, reading("lenient", tax_tx=3408.75, tax_total=4523.98))
    graded = grade(k, {"tax_tx": 3408.75, "tax_ga": 1115.23, "tax_total": 4520.0})
    assert not graded["passed"]


def test_a_field_wrong_under_every_reading_fails_and_scores_wrong():
    k = with_readings(TAX, reading("lenient", tax_tx=3408.75))
    graded = grade(k, {"tax_tx": 3400.0, "tax_ga": 1115.23, "tax_total": 4517.46})
    assert not graded["passed"] and graded["right"] == 2 and "mixed_readings" not in graded


def test_readings_compare_whole_values_of_sets_lists_and_maps():
    k = {"fields": [field("skus", "set", ["A-1"]), field("by_state", "map", {"CA": 1.0}, value_type="money")],
         "readings": [reading("wide", skus=["A-1", "B-2"], by_state={"CA": 1.0, "NV": 2.0})]}
    assert grade(k, {"skus": ["b-2", "a-1"], "by_state": {"ca": 1.0, "nv": 2.0}})["reading"] == "wide"
    assert not grade(k, {"skus": ["A-1", "B-2"], "by_state": {"CA": 1.0}})["passed"]


def test_set_alternatives_are_whole_values_too():
    spec = field("skus", "set", ["A-1"], also_accept=[["A-1", "B-2"]])
    assert passes(spec, ["B-2", "A-1"])
    assert not passes(spec, ["B-2"])
