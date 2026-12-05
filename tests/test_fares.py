import pytest

from harbourfare import PASSENGER_DISCOUNTS, ROUTES, format_cents, quote


def test_adult_off_peak_is_the_route_fare():
    assert quote("Downtown - Dartmouth", "adult") == 275


def test_child_pays_half():
    assert quote("Downtown - Woodside", "child") == 175


def test_student_discount_rounds_to_nickel():
    # 275 * 0.75 = 206.25 -> 205
    assert quote("Downtown - Dartmouth", "student") == 205


def test_peak_adds_twenty_percent():
    assert quote("Downtown - Woodside", "adult", peak=True) == 420


def test_bike_fee_is_added_after_discount():
    assert quote("Downtown - Woodside", "child", bike=True) == 275


@pytest.mark.parametrize("passenger", list(PASSENGER_DISCOUNTS))
@pytest.mark.parametrize("route", list(ROUTES))
@pytest.mark.parametrize("peak", [False, True])
def test_every_fare_is_a_multiple_of_five_cents(route, passenger, peak):
    assert quote(route, passenger, peak=peak) % 5 == 0


def test_unknown_passenger_type_is_rejected():
    with pytest.raises(ValueError, match="unknown passenger type"):
        quote("Downtown - Dartmouth", "pet")


def test_format_cents():
    assert format_cents(1250) == "$12.50"
    assert format_cents(5) == "$0.05"


def test_senior_fare_is_forty_percent_off():
    # Council decision #12: 40% off for riders 65+.
    assert quote("Downtown - Woodside", "senior") == 210
    assert quote("Downtown - Woodside", "senior", peak=True) == 250
