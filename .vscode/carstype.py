class carstype:
   car = "range"
   def __init__ (self, name, type):
     self.name = name
     self.type = type

car1 = carstype("range rover", "Electric")
car2 = carstype("Range", "petrol")

print(car1.name, "is", car1.type)
print(car2.name, "is", car2.type)
print(car1.car)