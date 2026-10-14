from exo_10 import Adventurer,Katana,Fork,MorningStar

katana_gyal = Adventurer(50,3,Katana())

fork_gyal = Adventurer(5,1,Fork())

fork_gyal.hit(katana_gyal)
katana_gyal.hit(fork_gyal)
print("----------test--------------")

print(f"Katana gyal has {katana_gyal.hp} hp")

morning_star_gyal = Adventurer(10,3,MorningStar())

while morning_star_gyal.hp > 0 and katana_gyal.hp > 0:
    morning_star_gyal.hit(katana_gyal)
    katana_gyal.hit(morning_star_gyal)
    print("----------test--------------")

    print(f"Katana gyal has {katana_gyal.hp} hp")
    print(f"MorningStar gyal has {morning_star_gyal.hp} hp")


print("----------End results--------------")
print(f"Katana gyal has {katana_gyal.hp} hp")
print(f"Fork gyal has {fork_gyal.hp} hp")
print(f"MorningStar gyal has {morning_star_gyal.hp} hp")