def alladded(listes):
    for i in listes: # meme pas nécessaire
        value = grid[0][0] + grid[0][1] + grid[0][2]
        value += grid[1][0] + grid[1][1] + grid[1][2]
        value += grid[2][0] + grid[2][1] + grid[2][2]
    print(value)

grid = [
    [1,2,3],
    [4,5,6],
    [7,8,9]
]

alladded(grid)

#comment le rendre non figé, quid si je rajoute une ligne dans ma grid?
#voir corrections prof (17.03)
