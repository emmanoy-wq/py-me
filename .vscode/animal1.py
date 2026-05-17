from animal import animal

class lion(animal):
    def make_sound(self):
        print(self.name, "roars")
class elephant(animal):
    def make_sound(self):
        print(self.name, "trumpets")
class monkey(animal):
    def make_sound(self):
        print(self.name, "screeches")

Lion = lion ("simba", 5)
Elephant = elephant ("dumbo", 10)
Monkey = monkey("george", 8)

print(Lion.name)
print (Lion.age)

print(Elephant.name)
print(Elephant.age)

print(Monkey.name)
print(Monkey.age)

Lion.eat()
Elephant.eat()
Monkey.eat()

Lion.sleep()
Elephant.sleep()
Monkey.sleep()
