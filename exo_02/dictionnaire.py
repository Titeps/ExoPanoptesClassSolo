from statistics import mean

def scores(liste): #ou "array" (liste en anglais)
    score = {"min": None, "max" : None, "avg" : None}
    score["min"] = min(liste)
    score["max"] = max(liste)
    score["avg"] = mean(liste)
    
    return score

#voir longue version prof.