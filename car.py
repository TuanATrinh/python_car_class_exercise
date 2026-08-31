class Car:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
        self.speed = 0
        self.engine_running = False

    def start_engine(self):
        self.engine_running = True
        print("Vroom!")

    def stop_engine(self):
        self.engine_running = False
        print("Engine stopped")

    def honk_horn(self):
        print("Beep beep!")

    def accelerate(self, speed):
        self.speed = speed
        print(f"Speed: {self.speed} mph")

    def brake(self):
        self.speed = 0
        print("Braking")


# Test
car = Car("Honda", "Accord", 2017)

car.start_engine()
car.honk_horn()
car.accelerate(60)
car.brake()
car.stop_engine()