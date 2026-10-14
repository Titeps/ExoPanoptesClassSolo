from random import randint, choice

class Fruit:
    def __init__(self, name = str, nutritional_value = int):
        self.name = name
        self.nutritional_value = nutritional_value

class Pear(Fruit):
    def __init__(self):
        super().__init__( "poire", randint(1,3))

class Apple(Fruit):
    def __init__(self):
        super().__init__(choice(["Jonagold","Granny Smith","Golden"]), 2)

#-----------------------------------------------------------------------------------------------

class Kirby:
    def __init__(self):
        self.hp = 1
        self.weight = 1

    def eat(self,fruit: Fruit):
        print(f"Fruit mangé : une {fruit.name} ")
        self.hp += fruit.nutritional_value
        self.weight += 1
    

fruits = [Apple(),Apple(),Pear(),Pear()]
kirby = Kirby()
while len(fruits) !=0:
    kirby.eat(fruits[0])
    print(f"Le poids de Kirby est de {kirby.weight}.")
    print(f"La vie de Kirby est de {kirby.hp}.\n")
    fruits.pop(0)

if len(fruits) == 0:
    print(f"Le poids de Kirby est de {kirby.weight}.")
    print(f"La vie de Kirby est de {kirby.hp}.")
    print("Il n'y a plus rien à manger.")

