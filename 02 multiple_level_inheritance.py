class Animal:
    def __init__(self):
        self.is_alive = True

    def eat(self):
        print(f"This animal is eating")

    def sleep(self):
        print(f"This animal is sleeping")

# parent classes:

class Prey(Animal):
    def flee(self):
        print('This animal is fleeing')

class Predator(Animal):
    def hunt(self):
        print('This animal is hunting')



# child classes:
class Rabbit(Prey):
    pass

class Hawk(Predator):
    pass

class Fish(Prey, Predator): #Multiple Inheritance!
    pass


rabbit = Rabbit()
hawk = Hawk()
fish = Fish()

hawk.hunt()
rabbit.flee()
fish.hunt()
fish.flee()

#access methods from 2 levels back:
rabbit.eat()
hawk.sleep()