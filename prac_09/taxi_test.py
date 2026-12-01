"""Taxi Test - Client Code"""

from prac_09.car import Car
from prac_09.taxi import Taxi

my_taxi = Taxi("Prius 1", 100)
print(f"{my_taxi} fare: {my_taxi.get_fare()}")

my_taxi.drive(40)
print(f"{my_taxi} fare: {my_taxi.get_fare()}")

my_taxi.add_fuel(200)
my_taxi.start_fare()

print(f"{my_taxi} fare: {my_taxi.get_fare()}")

my_taxi.drive(100)
print(f"{my_taxi} fare: {my_taxi.get_fare()}")

print(Taxi.price_per_km)
print(my_taxi.price_per_km)
