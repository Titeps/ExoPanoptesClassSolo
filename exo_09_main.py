from exo_09_Farming import Village,Forest,Mine

village = Village()
forest = Forest()
mine = Mine()

for _ in range(5):
    print(f"The village is at level {village.evol} and has {village.workers} workers.")
    for key,value in village.reserve.items():
        print(f"The village has {value} {key}")
    go_mine = int(input("How many workers goes to the mine ? "))
    if go_mine > village.workers:
        go_mine = village.workers
   
    for k in range(go_mine):
        key,value = mine.extract()
        village.reserve[key] =  village.reserve.get(key,0) + value
    go_forest = int(input(f"How many workers goes to the forest ({village.workers-go_mine} left) ? "))
    if go_forest > (village.workers-go_mine):
        go_forest = (village.workers - go_mine)
    for k in range(go_forest):
        key,value = forest.extract()
        village.reserve[key] =  village.reserve.get(key,0) + value

    village.upgrade()

    print("\n------NEXT DAY-----\n")