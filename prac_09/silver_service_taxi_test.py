"""
CP1404 Practical
Tests for the SilverServiceTaxi class
"""

from silver_service_taxi import SilverServiceTaxi


def main():
    """Test the SilverServiceTaxi class."""
    taxi = SilverServiceTaxi("Test Fancy Taxi", 100, 2)

    taxi.drive(18)
    print(taxi)

    fare = taxi.get_fare()
    print(f"Fare: ${fare:.2f}")

    # Expected result after rounding in Taxi.get_fare()
    assert abs(fare - 48.8) < 0.01, "Fare should be about $48.80"


if __name__ == "__main__":
    main()
