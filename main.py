from models import Customer, Captain
from vehicles.bike import Bike
from rides.ride import Ride


def main():

    # Create customers
    customer1 = Customer(
        "Rahul Sharma",
        "CU101",
        9876543210,
        "rahul@gmail.com",
        2000
    )

    customer2 = Customer(
        "Priya",
        "CU102",
        9876543211,
        "priya@gmail.com",
        1500
    )

    # Create vehicles
    bike1 = Bike("TS09AB1234", "Honda", "Activa", 110)
    bike2 = Bike("TS09AB5678", "TVS", "Jupiter", 125)

    # Create captains
    captain1 = Captain(
        "Bikram",
        "CP101",
        9876543212,
        "vikram@gmail.com"
    )

    captain2 = Captain(
        "Aditya Kumar",
        "CP102",
        9876543213,
        "aditya@gmail.com"
    )

    # Assign helmets and vehicles
    captain1.has_helmet = True
    captain1.assign_vehicle(bike1)

    captain2.has_helmet = True
    captain2.assign_vehicle(bike2)

    # Make captains available
    captain1.go_online()
    captain2.go_online()

    # Create rides
    ride1 = Ride(customer1, "Sattva", "Ayappa Society", 10)
    ride2 = Ride(customer2, "Miyapur", "Hitech City", 15)

    # First ride
    print("\n========== RIDE 1 ==========")

    ride1.assign_captain(captain1)
    ride1.start_ride()
    ride1.complete_ride()
    ride1.get_ride_details()

    # Second ride
    print("\n========== RIDE 2 ==========")

    ride2.assign_captain(captain2)
    ride2.start_ride()
    ride2.complete_ride()
    ride2.get_ride_details()

    # Display customer balances
    print("\n========== CUSTOMER BALANCES ==========")

    print(
        f"{customer1.get_name()}: "
        f"₹{customer1.get_wallet_balance()}"
    )

    print(
        f"{customer2.get_name()}: "
        f"₹{customer2.get_wallet_balance()}"
    )


if __name__ == "__main__":
    main()
