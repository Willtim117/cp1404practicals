"""Silver Service Taxi Test - Client Code"""

from prac_09.silver_service_taxi import SilverServiceTaxi

my_taxi = SilverServiceTaxi("Tesla 10", 100, 2)
print(f"{my_taxi} Fare: ${my_taxi.get_fare():.2f}")

my_taxi.drive(18)
print(f"{my_taxi}")

fare = my_taxi.get_fare()
print(f"Fare: ${fare:.2f}")
assert fare == 48.80
print("CORRECT!")

