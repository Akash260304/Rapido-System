
from payments.payment import Payment


class Ride:
    def __init__(self, customer, pickup, drop, distance):
        self.customer = customer
        self.captain = None
        self.pickup = pickup
        self.drop = drop
        self.distance = distance
        self.fare = 0
        self.status = "REQUESTED"
        self.payment = Payment()

    def assign_captain(self, captain):
        if self.status != "REQUESTED":
            raise ValueError("Ride is not available for assignment")

        if captain.is_available:
            self.captain = captain
            self.status = "ASSIGNED"
            captain.go_offline()
        else:
            raise ValueError("Captain is not available")

    def start_ride(self):
        if self.status != "ASSIGNED":
            raise ValueError("Ride is not assigned")

        self.status = "ONGOING"

    def complete_ride(self):
        if self.status != "ONGOING":
            raise ValueError("Ride must be ongoing before completing")

        vehicle = self.captain.vehicle

        self.fare = (
            vehicle.base_fare +
            self.distance * vehicle.per_km_rate
        )

        # Process payment before completing the ride
        self.payment.process_payment(self.customer, self.fare)

        self.status = "COMPLETED"
        self.captain.go_online()

        print(f"Ride completed. Total fare: ₹{self.fare}")

    def cancel_ride(self):
        if self.status in ("ASSIGNED", "REQUESTED"):
            if self.captain:
                self.captain.go_online()
                self.captain = None

            self.status = "CANCELLED"
            print("Ride cancelled!")
        else:
            raise ValueError("Ride cannot be cancelled")

    def reject_ride(self):
        if self.status == "ASSIGNED":
            self.status = "REQUESTED"
            self.captain.go_online()
            self.captain = None
            print("Captain rejected the ride. Looking for another captain.")
        else:
            raise ValueError("No ride is assigned")

    def get_ride_details(self):
        print(f"Destination: {self.pickup} ---> {self.drop}")
        print(f"Distance: {self.distance} km")
        print(f"Customer Name: {self.customer.get_name()}")
        print(
            f"Captain Name: "
            f"{self.captain.get_captain_name() if self.captain else 'Not assigned'}"
        )
        print(f"Ride Status: {self.status}")
        print(f"Ride Fare: ₹{self.fare}")
