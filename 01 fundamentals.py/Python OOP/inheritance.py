#Topic 6: Inheritance (A class can reuse the attributes and methods of another class)
#Suggestion: this is a guess at the next topic after encapsulation. Change it or remove it if you planned something else.
class Vehicle:
    def __init__(self, brand, color):
        self.brand = brand
        self.color = color
    def start_engine(self):
        print(f"The {self.color} {self.brand} engine has started.")

#Car is the child class and Vehicle is the parent class. Car gets start_engine() without writing it again.
class Car(Vehicle):
    def __init__(self, brand, color, doors):
        super().__init__(brand, color)  # Calls the parent constructor
        self.doors = doors
    def show_doors(self):
        print(f"The {self.brand} has {self.doors} doors.")

car1 = Car("BMW", "Black", 4)
car1.start_engine()   #method from Vehicle
car1.show_doors()     #method from Car
print(isinstance(car1, Vehicle))   #True, because a Car is also a Vehicle
