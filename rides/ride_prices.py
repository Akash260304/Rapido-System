class RidePrice:
    def calculate_fare(self, distance, vehicle):
        return vehicle.base_fare + distance * vehicle.per_km_rate