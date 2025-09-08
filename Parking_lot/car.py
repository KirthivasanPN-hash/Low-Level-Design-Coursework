from vehicle_type import VehicleType
from vehicle import Vehicle

'''
super is defined to use parent class properties
equivalent with super but super() is cleaner, more maintainable, and works better with multiple inheritance:
Vehicle.__init__(self, license_plate, VehicleType.CAR)

'''


class Car(Vehicle):
    def __init__(self, license_plate):
        super().__init__(license_plate, VehicleType.CAR)
