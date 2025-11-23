"""
CP1404/CP5632 Practical
Taxi class (inherits from Car)
"""

from car import Car


class Taxi(Car):
    """Specialised Car that includes fare calculation."""

    price_per_km = 1.23  # class variable shared by all Taxis

    def __init__(self, name, fuel):
        """Initialise a Taxi using the Car class."""
        super().__init__(name, fuel)
        self.current_fare_distance = 0

    def __str__(self):
        """Return a string with Taxi details and fare info."""
        return (f"{super().__str__()}, {self.current_fare_distance}km on current fare, "
                f"${self.price_per_km:.2f}/km")

    def get_fare(self):
        """Return the fare for the current trip (rounded to nearest 10c)."""
        fare = self.price_per_km * self.current_fare_distance
        return round(fare, 1)

    def start_fare(self):
        """Reset the fare distance ready for a new trip."""
        self.current_fare_distance = 0

    def drive(self, distance):
        """Drive the Taxi and also track the distance for fare."""
        distance_driven = super().drive(distance)
        self.current_fare_distance += distance_driven
        return distance_driven
