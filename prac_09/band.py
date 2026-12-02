"""Band Class"""


class Band:
    """Band Class"""

    def __init__(self, name=""):
        """Initialize a Band"""
        self.name = name
        self.musicians = []

    def __str__(self):
        """Return a string representation of a Band"""
        return f"{self.name} ({', '.join(str(musician) for musician in self.musicians)})"

    def __repr__(self):
        """Return a string representation of a Musician, showing the variables."""
        return vars(self)

    def add(self, musician):
        """Add a musician to band ensemble."""
        self.musicians.append(musician)

    def play(self):
        """Return a string showing what each musician is playing (or that they need an instrument)."""
        if not self.musicians:
            return f"{self.name} needs a musician!"
        band_strings = []
        for musician in self.musicians:
            band_strings.append(f"{musician.play()}")

        return "\n".join(band_strings)




