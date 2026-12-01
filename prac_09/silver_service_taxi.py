"""
CP1404/CP5632 Practical
Car class
"""
from prac_09.taxi import Taxi


class SilverServiceTaxi(Taxi):
    """Specialized version of a Car that includes fare costs."""
    flagfall = 4.50

    def __init__(self, name, fuel, fanciness):
        """Initialize a Taxi instance, based on parent class Car."""
        super().__init__(name, fuel)
        self.fanciness = fanciness
        self.price_per_km *= fanciness

    def __str__(self):
        """Return a string like a Car but with current fare distance."""
        return f"{super().__str__()} plus flagfall of ${self.flagfall:.2f}"

    def get_fare(self):
        """Return the price for the taxi trip."""
        return self.price_per_km * self.current_fare_distance + self.flagfall


if __name__ == '__main__':

    t1 = SilverServiceTaxi("Hummer", 100, 4)

    print(t1)
