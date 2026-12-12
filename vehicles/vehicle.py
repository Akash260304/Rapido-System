class Vehicle:
    requires_helmet = False
    def __init__(self, vehicle_no, vehicle_type, brand, model, base_fare,per_km_rate):
        self.vehicle_no = vehicle_no
        self.vehicle_type = vehicle_type
        self.brand = brand
        self.model = model
        self.base_fare = base_fare
        self.per_km_rate = per_km_rate
        
    def get_vehicle_details(self):
        print(f"Vehicle Number: {self.vehicle_no}")
        print(f"Vehicle Type: {self.vehicle_type}")
        print(f"Vehicle Brand: {self.brand}")
        print(f"Vehicle Model: {self.model}")

    def get_vehicle_number(self):
        return self.vehicle_no

    def get_vehicle_type(self):
        return self.vehicle_type

    def get_vehicle_model(self):
        return self.model

    