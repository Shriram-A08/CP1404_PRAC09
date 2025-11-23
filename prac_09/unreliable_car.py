"""
CP1404 Practical
UnreliableCar class (inherits from Car)
"""

from random import randint
from car import Car


class UnreliableCar(Car):
    """Car that only drives sometimes depending on reliability."""

    def __init__(self, name, fuel, reliability):
        """Initialise an UnreliableCar."""
        super().__init__(name, fuel)
        self.reliability = reliability

    def drive(self, distance):
        """Try to drive the given distance, based on reliability."""
        random_number = randint(0, 100)

        if random_number >= self.reliability:
            distance = 0

        return super().drive(distance)
