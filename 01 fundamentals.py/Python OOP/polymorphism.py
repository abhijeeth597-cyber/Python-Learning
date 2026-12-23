#Topic 7: Polymorphism (Different classes can have the same method name, and each one does it in its own way)
#Suggestion: this is a guess at the next topic after inheritance. Change it or remove it if you planned something else.
class Vehicle:
    def __init__(self, brand):
        self.brand = brand
    def move(self):
        print(f"The {self.brand} is moving.")

class Car(Vehicle):
    def move(self):
        print(f"The {self.brand} car drives on the road.")

class Boat(Vehicle):
    def move(self):
        print(f"The {self.brand} boat sails on the water.")

#The loop calls the same method on every object. Python picks the right version for each class.
vehicles = [Car("BMW"), Boat("Yamaha"), Vehicle("Hero")]
for vehicle in vehicles:
    vehicle.move()
