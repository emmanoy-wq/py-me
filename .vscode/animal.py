class animal:
    def __init__(self, name, age):
        self.name = name 
        self.age = age
    def eat(self):
        print(self.name, "is eating")

    def sleep(self):
        print(self.name, "is sleeping")

my_dog = animal("dog", 8)
my_dog.eat()
my_dog.sleep()