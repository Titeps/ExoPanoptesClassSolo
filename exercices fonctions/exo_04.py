from random import randint

def listofnumb( number ):
    list_in_english_for_dorian = []
    for _ in range(number):
        num = randint(1,6)
        list_in_english_for_dorian.append(num) #je peux mettre le randint dans append.() et supp la ligne 6.
        
    return list_in_english_for_dorian

user_num = int(input("Choisis le nombre de chiffre a afficher : "))
print(listofnumb(user_num))