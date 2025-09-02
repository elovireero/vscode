
class Animal:   # "Grandparent"

    def __init__(self, name):
        self.name = name

    def eat(self):
        print(f"{self.name} is eating")

    def sleep(self):
        print(f"{self.name} is sleeping")


class Prey(Animal): # "Parent"
    def flee(self):
        print(f"{self.name} is fleeing")

class Predator(Animal): # "Parent"
    def hunt(self):
        print(f"{self.name} is hunting")

class Wabbit(Prey): # "Child"
    pass

class Hawk(Predator): # "Child"
    pass

class Fish(Prey, Predator): 
    pass


wabbit = Wabbit("Bob")
hawk = Hawk("Tony")
fish = Fish("Dead")


fish.hunt()


