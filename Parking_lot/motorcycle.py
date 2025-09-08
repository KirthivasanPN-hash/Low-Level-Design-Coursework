from vehicle_type import VehicleType
from vehicle import Vehicle

class Motorcycle(Vehicle):
    def __init__(self, license_plate):
        super().__init__(license_plate, VehicleType.MOTORCYCLE)
