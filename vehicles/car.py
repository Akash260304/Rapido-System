from .vehicle import Vehicle

class Car(Vehicle):

    def __init__(self, vehicle_no, brand, model,seat_capacity):
        super().__init__(vehicle_no, 'Car', brand, model, 50, 18)
        self.seat_capacity = seat_capacity

    def get_seat_capacity(self):
        return self.seat_capacity