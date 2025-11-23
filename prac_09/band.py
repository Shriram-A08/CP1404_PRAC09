"""
CP1404 Practical
Band class for Musicians example
"""


class Band:
    """Represent a Band."""

    def __init__(self, name=""):
        """Initialise a Band with a name and empty musician list."""
        self.name = name
        self.musicians = []

    def __str__(self):
        """Return a string representation of the Band."""
        return f"{self.name} ({', '.join(str(m) for m in self.musicians)})"

    def add(self, musician):
        """Add a musician to the band."""
        self.musicians.append(musician)

    def play(self):
        """Make each musician play."""
        for musician in self.musicians:
            print(musician.play())
