# basics with encapsulation
class Dog:
    def __init__(self,name, age):
        self.name = name
        self._age = age

    def bark(self):
        print(f"woof my name is {self.name}")

    def info(self):
        print(f"{self.name} is {self._age} years old")

    def birthday(self):
        self._age += 1
        print(f"{self.name} is now {self._age} years old")


d1 = Dog("bruno", 3)
d1.bark()
d1.info()
d1.birthday()

# inheritance  (a child class inherits from a parent class)  

class Vehicle:
    def __init__(self, brand):
        self.brand =  brand 

    def drive(self):
        print(f"the {self.brand} vehicle is driving")

class Car(Vehicle):
    def honk(self):
        print("beep beeeeep!!!!!!!!!")


c1 = Car("toyota")

c1.drive()
c1.honk()

# overriding 

class Vehicle:
    def move(self):
      print("vehicle is moving")

class Car(Vehicle):
    def move(self):
        print("car is driving")

# polymorphism 

class Dog:
    def speak(self):
        print("woof")

class Cat:
    def speak(self):
        print("meow")

# will automatically use the corerect,ethod for each object

animals = [Dog(), Cat()]
for animal in animals:
    animal.speak()



# polymorphism example

class Wizard:
    def attack(self):
        print("wizard casts a spell!")

class Knight:
    def attack(self):
        print("knight swings his sword!")

characters = [Wizard(), Knight()]
for character in characters:
    character.attack()



