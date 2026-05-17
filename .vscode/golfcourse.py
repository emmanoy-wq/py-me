class Golfcourse:
    def __init__ (self, name, location, holes, price):
        self.name = name
        self.location = location 
        self.holes = holes
        self.price = price
    def view_golfcourse_details(self):
        print("this is", self.name, "located at", self.location, "and has", self.holes, "and costs £", self.price)
my_golfcourse1 = Golfcourse("Articanbeach", "lagos", 18, 20)
my_golfcourse2 = Golfcourse("soton", "UK", 30, 100)
my_golfcourse1.view_golfcourse_details()
my_golfcourse2.view_golfcourse_details()