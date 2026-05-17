class house:

    def __init__(self, name, bedrooms, windows, doors):
        self.name = name 
        self.bedrooms = bedrooms
        self.windows = windows
        self.doors = doors 

    def view_house_details(self):
        print("This is", self.name, "and has", self.windows, "windows", self.bedrooms, "bedrooms")
this_house = house("my house", 5, 8, 9)
this_house.view_house_details()