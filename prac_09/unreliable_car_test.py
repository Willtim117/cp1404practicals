"""UnreliableCar Test"""

from prac_09.unreliable_car import UnreliableCar

cars = [UnreliableCar("Car 1", 500, 30),
        UnreliableCar("Car 2", 500, 30)]

for car in cars:
    count = 0
    while car.odometer < 400:
        car.drive(40)
        count += 1
    print(f"{car.name}: {count} drives to 400km")
