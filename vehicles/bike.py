from .vehicle import Vehicle

class Bike(Vehicle):

    requires_helmet = True

    def __init__(self, vehicle_no, brand, model,engine_capacity):
        super().__init__(vehicle_no, "Bike", brand, model,20,8)
        self.engine_capacity = engine_capacity
        self.__is_helmet_available = False

    def get_vehicle_details(self):
        super().get_vehicle_details()
        print(f"Helmate Available: {self.is_helmet_available}")
    @property
    def is_helmet_available(self):
        return self.__is_helmet_available

    @is_helmet_available.setter
    def is_helmet_available(self,value):
        if not isinstance(value,bool):
            raise TypeError(f"Valus must be True or False")
        self.__is_helmet_available = True

