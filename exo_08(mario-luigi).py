#redefinition des valeur dans les param du ctor ou dans les attributs?
from random import randint


class Enemy():
    def __init__(self, point , deadly = True):
        self.point = point
        self.deadly = deadly

class Goomba(Enemy):
    def __init__(self):
        super().__init__(100)

class Turtle(Enemy):
    def __init__(self):
        super().__init__(200)

class Mushroom(Enemy):
    def __init__(self):
        super().__init__(1000,False)
#------------------------------------------------------
class Hero():
    def __init__(self,jump_height,points = 0,is_dead = False):
        self.is_dead = is_dead
        self.points = points
        self.jump_height = jump_height

    def jump(self,enemy : Enemy):
        if enemy.deadly == True:
            if randint(0,1) == 0:
                self.is_dead = True
            else:
                self.points += enemy.point
        else :
            self.points += enemy.point

class Mario(Hero):
    def __init__(self): 
        super().__init__(4.0) 

class Luigi(Hero):
    def __init__(self): 
        super().__init__(4.5)
# ----------main----------------------------
goomba = Goomba()
turle = Turtle()
mushroom = Mushroom()
mario = Mario()
luigi = Luigi()

mario.jump(mushroom)
mario.jump(goomba)
mario.jump(turle)
luigi.jump(mushroom)
luigi.jump(goomba)
luigi.jump(turle)

print(f"Mario's points : {mario.points} and he's dead ? {mario.is_dead}")
print(f"Luigi's points : {luigi.points} and he's dead ? {luigi.is_dead}")

