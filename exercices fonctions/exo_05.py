def numofletter(word = str,letter = str):
    num = 0
    for _ in word:
        if letter == _:
            num +=1
    return num

print(numofletter("hahahhahaha","h"))