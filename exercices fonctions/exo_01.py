def word(mot = str):
    global user_word
    user_word = list(user_word)
    new_word = ""
    
    for i in mot:
        removed = user_word.pop(-1)
        new_word += removed
    return new_word

user_word = input("Entre un mot : ")

print(word(user_word))

#version courte dans corrigé.
#eviter d'utiliser global!!!
#voir notes word
