from parking_lot import ParkingLot
from level import Level
from car import Car
from motorcycle import Motorcycle
from truck import Truck

class ParkingLotDemo:
    @staticmethod
    def run():
        parking_lot = ParkingLot.get_instance()
        parking_lot.add_level(Level(1,100))
        parking_lot.add_level(Level(2, 80))

        car = Car("ABC123")
        truck = Truck("XYZ789")
        motorcycle = Motorcycle("M1256")

        # park vehicles
        parking_lot.park_vehicle(car)
        parking_lot.park_vehicle(truck)
        parking_lot.park_vehicle(motorcycle)

        # display availability
        parking_lot.display_availability()

        # unpark vehicle
        parking_lot.unpark_vehicle(motorcycle)

        # display updates
        parking_lot.display_availability()

if __name__ == "__main__":
    ParkingLotDemo().run()