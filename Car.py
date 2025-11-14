import math

class Car:
    """A class car that establishes a car and simulates its turns and 
    coordinates.

    Attributes:
        x (float): The car's x-coordinate.
        y (float): The car's y-coordinate.
        heading (float): The direction the car is heading in.
    """
    
    def __init__(self, x=0.0, y=0.0, heading=0.0):
        """Initialize a car instance.

        Args:
            x (float): The car's x-coordinate.
            y (float): The car's y-coordinate.
            heading (float): The direction the car is heading in.
        """
        self.x = x
        self.y = y
        self.heading = heading

    def turn(self, degrees=0.0):
        """Turns the car in a direction in degrees.

        Args:
            degrees (float): Amount of degrees car is turning.
        """
        self.heading = self.heading + degrees
        self.heading % 360

    def drive(self, distance=0.0):
        """Moves the car the directing its heading.

        Args:
            distance (float): Distance cars moves numerican amounf.
        """
        d = self.distance
        h = math.radians(self.heading)
        self.x += d * math.sin(h)
        self.y -= d * math.cos(h)

def sanity_check():
    """Moves and returns car distance.

    Turns 90 degrees, drives 10 miles, turns 30 degrees, drives 20 miles.

    Returns:
        Car: The cars location and coordinates.
    """
    car = Car()
    car.turn(90)
    car.drive(10)
    car.turn(30)
    car.drive(20)
    print(f"Location: {car.x}, {car.y}")
    print(f"Heading: {int(car.heading)}")
    return car

if __name__ == "__main__":
    sanity_check()