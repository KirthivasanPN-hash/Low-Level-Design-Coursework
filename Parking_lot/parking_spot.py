from vehicle_type import VehicleType
from vehicle import Vehicle

class ParkingSpot(object):
    def __init__(self, spot_number):
        self.spot_number = spot_number
        self.vehicle_type = VehicleType.CAR
        self.parked_vehicle = None


    def  is_available(self):
        return self.parked_vehicle is None


    def park(self, vehicle: Vehicle) -> None:
        if self.is_available() and vehicle.get_type() == self.vehicle_type:
            self.parked_vehicle = vehicle

        else:
            raise ValueError("Invalid vehicle type or spot already parked")


    def unpark_vehicle(self):
        self.parked_vehicle = None


    def get_vehicle_type(self) -> VehicleType:
        return self.vehicle_type

    def get_parked_vehicle(self) -> Vehicle:
        return self.parked_vehicle

    def get_spot_number(self) -> int:
        return self.spot_number