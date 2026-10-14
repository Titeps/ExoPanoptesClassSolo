from random import choice, randint


class Fruit():
    def __init__(self,name,nutritional_value):
        self.name = name
        self.nutritional_value = nutritional_value

class Kirby():
    def __init__(self):
        self.hp = 1
        self.weight = 1

    def eat(self, fruit : Fruit):
        print("eating : " + fruit.name)
        self.hp += fruit.nutritional_value
        self.weight +=1

class Pear(Fruit):
    def __init__(self):
        super().__init__("poire",randint(1,3))

class Apple(Fruit):
    apple_types = ["Jonagold", "Golden", "Granny Smith"]

    def __init__(self):
        super().__init__(choice(self.apple_types), 2)

fruits = [Apple(),Apple(),Pear(),Pear()]
kirby = Kirby()
while len(fruits) != 0:
    kirby.eat(fruits.pop(0))
    

print(kirby.weight , kirby.hp)


