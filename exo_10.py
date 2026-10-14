
class Weapon():
    def __init__(self, damage : int, solidity : int):
        self.damage = damage
        self.solidity = solidity

    def attack(self) :
        self.solidity -=1
        if (self.solidity > 0):
            return self.damage
        else:
            return 1

class Katana(Weapon):
    def __init__(self ):
        super().__init__(5,3)

class Fork(Weapon):
    def __init__(self):
        super().__init__(2,6)

class MorningStar(Weapon):
    def __init__(self):
        super().__init__(4,4)

#---------------------Hero-------------------------
class Adventurer():
    def __init__(self, hp : int, strength : int, weapon : Weapon):
        self.hp = hp
        self.strength = strength
        self.weapon = weapon

    def hit(self,other):
        if type(other) is Adventurer :
            other.hp -= self.weapon.attack() * self.strength
        else :
            print("Needs to hit a type of Adventurer")


