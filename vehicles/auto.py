from .vehicle import Vehicle

class Auto(Vehicle):
    def __init__(self, vehicle_no, brand, model,fuel_type):
        super().__init__(vehicle_no, 'Auto', brand, model, 30, 12)
        self.fuel_type = fuel_type

    def get_vehicle_details(self):
        super().get_vehicle_details()
        print(f"Fuel Type: {self.fuel_type}")