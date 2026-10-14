def keydic(dictionary):
    greater = None
    name = None

    for key, value in dictionary.items():
        if greater is None or value > greater:
            greater = value
            name = key
    print(name) 


scores = {"Mu" : 15, "Ri" : -2 ,"El" : 8, "Ma" : 16, "Hl" : 4}

keydic(scores)



# scores = {"Mu" : randint(-10,10), "Ri" : randint(-10,10) ,"El" : randint(-10,10), "Ma" : randint(-10,10), "Hl" : randint(-10,10)}