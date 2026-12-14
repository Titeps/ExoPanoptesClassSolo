from random import randint

print("Essayer d'atteindre une valeur égale à 19, 20 ou 21.")

value = randint(1, 10)
answer = 'o'

while answer == 'o' and value <= 21 :
    print(f"Value: {value}")
    answer = input("Voulez-vous continuer (o/n):")
    while answer not in ('o', 'n'):
        answer = input("Voulez-vous continuer (o/n):")
    if answer == 'o':
        value += randint(1, 10) #fonctionne pö
 
print(f"Value: {value}")
if value >= 19 and value <= 21 :
    print("Gagné!")
else :
    print("Perdu!")



