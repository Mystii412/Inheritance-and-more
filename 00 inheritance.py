class Animal:
    def __init__(self, name):
        self.name = name
        self.is_alive = True
    def eat(self):
        print(f"{self.name} is eating")

    def sleep(self):
        print(f"{self.name} is sleeping")

animal = Animal('Billy')
animal.eat()
animal.sleep()

#Inheritance - what grandma gave us (she's an animal)

class Dog(Animal): #Notice the ( ) with the parent class passed in - parent class being what we inherit from
    def speak(self):
        print(f'{self.name} says Woof')
    def fetch(self):
        print(f'{self.name} fetched the ball or smth idk')

class Cat(Animal):
    def speak(self):
        print(f'{self.name} says Meow')

class Mouse(Animal):
    def speak(self):
        print(f'{self.name} says Oh boy')

class Fish(Animal):
    def swim(self):
        print(f"{self.name} is swimming")

dog = Dog('Scooby Doo')
cat = Cat('Garfield')
mouse = Mouse('Mickey')
fish = Fish('nemo')

dog.sleep()
cat.eat()
mouse.sleep()
fish.eat()

dog.speak()
cat.speak()
mouse.speak()
fish.swim()
dog.fetch()

#Why use inheritance:
# Inheritance allows a class to reuse code from another class.
# The parent class provides common attributes and methods.
# Child classes inherit them and can also have unique behaviors.
# This helps make your code shorter, easier to maintain, and more flexible.