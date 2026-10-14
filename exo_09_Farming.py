from random import randint


class Farmable():
    def __init__(self,ressource ,production_max = 3):
        self.ressource = ressource
        self.production_max = production_max

    def extract(self):
        return (self.ressource , randint(1,self.production_max))

class Forest(Farmable):
    def __init__(self):
        super().__init__("wood")

class Mine(Farmable):
    def __init__(self):
        super().__init__("rock")

class Village():
    
    def __init__(self):
        self.reserve = {}
        self.workers = 3
        self.evol = 1
    def upgrade(self):
        wood = self.reserve.get("wood", 0)
        rock = self.reserve.get("rock", 0)

        if wood >= 5 and rock >= 5:
            self.reserve["wood"] -= 5
            self.reserve["rock"] -= 5
            self.evol += 1
            self.workers += 2



    
