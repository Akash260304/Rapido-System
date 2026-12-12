from .user import User
from vehicles import Vehicle


class Captain(User):

    requires_helmet = False

    def __init__(self, name, user_id, phone, email):
        super().__init__(name, user_id, phone, email)
        self.__is_available = False
        self.__has_helmet = True

    def display_captain_details(self):
        self.display_user_details()
        self.vehicle.get_vehicle_details()
        print(f"Availability: {self.is_available}")
        
    # Captain Details
    def get_captain_name(self):
        return self.name
    
    def get_captain_id(self):
        return self.id
    
    def get_captain_phone_number(self):
        return self.phone
    
    def get_captain_email(self):
        return self.email


    #Vehicle Details
    def get_vehicle_number(self):
        return self.vehicle.get_vehicle_number()

    def get_vehicle_type(self):
        return self.vehicle.get_vehicle_type()

    def get_vehicle_model(self):
        return self.vehicle.get_vehicle_model()

    #Helmet Property
    @property
    def has_helmet(self):
        return self.__has_helmet

    @has_helmet.setter
    def has_helmet(self, value):
        if not isinstance(value, bool):
            raise TypeError("Helmet status must be True or False")
        self.__has_helmet = value

    def assign_vehicle(self, vehicle):
        if not isinstance(vehicle, Vehicle):
            raise TypeError("Invalid vehicle")

        if vehicle.requires_helmet and not self.__has_helmet:
            raise ValueError("Captain must have a helmet to use a bike")

        self.vehicle = vehicle

    #Change the Availability status
    def go_online(self):
            self.is_available = True
    
    def go_offline(self):
        self.is_available = False

    @property
    def is_available(self):
        return self.__is_available

    @is_available.setter
    def is_available(self,value):
        if not isinstance(value,bool):
            return TypeError(f"Attribute must be True or False currently it is initiated {self.value}")
        self.__is_available = value


