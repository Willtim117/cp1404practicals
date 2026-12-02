"""
Write a taxi simulator program that uses your Taxi and SilverServiceTaxi classes.

Each time, until they quit:

The user should be able to choose from a list of available taxis,
They can choose how far they want to drive,
At the end of each trip, show them the trip cost and add it to their bill.
"""

from prac_09.taxi import Taxi
from prac_09.silver_service_taxi import SilverServiceTaxi

MENU = """Main Menu
---------
C - Choose Taxi
D - Drive
Q - Quit
>>> """


# ========================================================================================================
# MAIN PROGRAM
# ========================================================================================================
def main():
    """Display Main Menu to manage Taxi Simulator (Display, ... Quit)."""
    print("Taxi Simulator 1.0 - by William Tim")
    print("Let's drive!")

    taxis = [Taxi("Prius", 100),
             SilverServiceTaxi("Limo", 100, 2),
             SilverServiceTaxi("Hummer", 200, 4)]
    bill_total = 0.0
    current_taxi = None

    # Main menu
    choice = ""
    while choice != "Q":
        # Get Choice
        choice = input(MENU).strip().upper()

        # Coose Taxi
        if choice == "C":
            print(f"Taxis available: ")
            display_taxis(taxis)

            taxi_choice = validate_taxi_choice(taxis)
            current_taxi = taxis[taxi_choice]
            print(f"{current_taxi.name} chosen. Current Rate: ${current_taxi.price_per_km:.2f}/km")
            print(f"Bill to date: ${bill_total:.2f}")

        # Drive
        elif choice == "D":
            if current_taxi is None:
                print("You need to choose a taxi before you can drive")
            else:
                distance = float(input("Drive how far? "))
                current_taxi.start_fare()
                current_taxi.drive(distance)
                bill_total += current_taxi.get_fare()

                print(f"Your {current_taxi.name} trip costs ${current_taxi.get_fare():.2f}")
                print(f"Bill to date: ${bill_total:.2f}")
        elif choice == "Q":
            pass

        # Invalid Choice Handling
        else:
            print("Invalid menu choice. Please enter C, D, Q")

    print(f"Total trip cost: ${bill_total:.2f}")
    print("Taxis are now:")
    display_taxis(taxis)


# ========================================================================================================
# Functions
# ========================================================================================================

def display_taxis(taxis: list):
    """Display Taxis available as a formatted list"""
    for i, taxi in enumerate(taxis):
        print(f"{i:>2} - {taxi}")


def validate_taxi_choice(taxis: list) -> int:
    """Prompt for and validate a taxi number."""
    taxi_choice = -1
    while taxi_choice < 0 or taxi_choice > len(taxis) - 1:
        try:
            taxi_choice = int(input("Choose taxi: "))
            if taxi_choice < 0 or taxi_choice > len(taxis) - 1:
                print(f"Invalid taxi number. Must be between 0 and {len(taxis) - 1}.")

        except ValueError:
            print("Enter a valid integer")
            taxi_choice = -1
    return taxi_choice


if __name__ == '__main__':
    main()
