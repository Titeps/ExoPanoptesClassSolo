class Flower:
    def __init__(self):
        self.growth = 0
        self.price = 5

    def water(self):
        self.growth += 1
        #pas de return sinon dans le print ça s'affichera value = x2

orchid = Flower()
orchid.water()
orchid.water()
print(f"Le prix de l'orchidée est de : {orchid.price}")
print(f"L'orchidée a grandi de : {orchid.growth} cran(s).") #pas .water parce qu'on veut afficher la ligne 7


