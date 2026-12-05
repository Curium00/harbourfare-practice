"""Fare rules for the Harbour Ferry crossings. All money is in cents."""

# Adult off-peak fare for each crossing.
ROUTES = {
    "Downtown - Dartmouth": 275,
    "Downtown - Woodside": 350,
    "Downtown - McNabs Island": 1250,
}

# Discount off the adult fare, in percent.
PASSENGER_DISCOUNTS = {
    "adult": 0,
    "child": 50,
    "student": 25,
    "senior": 40,
}

PEAK_SURCHARGE_PERCENT = 20
BIKE_FEE = 100


def round_to_nickel(cents: float) -> int:
    """Cash fares are rounded to the nearest 5 cents (halves round up)."""
    return int((cents + 2.5) // 5 * 5)


def quote(route: str, passenger: str, *, peak: bool = False, bike: bool = False) -> int:
    """Fare in cents for one passenger on one crossing."""
    if route not in ROUTES:
        raise ValueError(f"unknown route: {route}")
    if passenger not in PASSENGER_DISCOUNTS:
        raise ValueError(f"unknown passenger type: {passenger}")

    fare = float(ROUTES[route])
    if peak:
        fare = fare * (100 + PEAK_SURCHARGE_PERCENT) / 100
    fare = fare * (100 - PASSENGER_DISCOUNTS[passenger]) / 100
    if bike:
        fare += BIKE_FEE
    return round_to_nickel(fare)


def format_cents(cents: int) -> str:
    return f"${cents // 100}.{cents % 100:02d}"
