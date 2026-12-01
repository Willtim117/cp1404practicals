"""
CP1404/CP5632 Practical
Car class
"""
from prac_09.car import Car
import random


class UnreliableCar(Car):
    """Specialized version of a Car that sometimes doesn't drive."""

    def __init__(self, name, fuel, reliability):
        """Initialize an UnreliableCar instance."""
        super().__init__(name, fuel)
        self.reliability = reliability

    def __str__(self):
        """Return a string representation including reliability."""
        return f"{super().__str__()}, {self.reliability}%"

    def drive(self, distance):
        """Drive the car only if a random number is less than the reliability. Otherwise, drive 0 km."""
        if random.randint(1, 100) < self.reliability:
            distance_driven = super().drive(distance)

        else:
            distance_driven = 0
        return distance_driven


if __name__ == '__main__':
    my_car = UnreliableCar("Unreliable", 100, 50.7)

    print(my_car)
    print(f"Drove: {my_car.drive(40)}km")
