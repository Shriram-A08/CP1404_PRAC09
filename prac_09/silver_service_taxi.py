"""
CP1404/CP5632 Practical
SilverServiceTaxi class (inherits from Taxi)
"""

from taxi import Taxi


class SilverServiceTaxi(Taxi):
    """A fancier Taxi that has a higher price and a flagfall charge."""

    flagfall = 4.50

    def __init__(self, name, fuel, fanciness):
        """Initialise a SilverServiceTaxi."""
        super().__init__(name, fuel)
        self.fanciness = fanciness
        # Adjust price per km based on fanciness
        self.price_per_km = Taxi.price_per_km * fanciness

    def __str__(self):
        """Return a string showing details and flagfall."""
        return f"{super().__str__()} plus flagfall of ${self.flagfall:.2f}"

    def get_fare(self):
        """Calculate the fare, including the flagfall."""
        return super().get_fare() + self.flagfall
