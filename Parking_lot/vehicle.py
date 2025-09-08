from abc import ABC
from vehicle_type import VehicleType

# abstract class for different types of vehicles
# abstract base class suppose to be inherited not instantiated

class Vehicle(ABC):
    def __init__(self, license_plate: str, vehicle_type: VehicleType):
        self.license_plate = license_plate
        self.type = vehicle_type

    def get_type(self):
        return self.type