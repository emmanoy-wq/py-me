class Car:
    def __init__(self, make, model, year, doors):
        self.make = make
        self.model = model
        self.year = year 
        self.doors = doors
    def view_car_details(self):
        print("this is a", self.year, self.make, self.model, "and had", self.doors, "doors")
my_car = Car("benz", "B180", 2000, 4)
car_2 = Car("toyota", "camry", 2020, 4)
my_car.view_car_details()
car_2.view_car_details()