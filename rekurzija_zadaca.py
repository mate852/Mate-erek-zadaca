def unazad(string):
    if string == "":   #baza string prazan
        return ""
    else:  #ako nije prazan makni zadnje slovo
        return string[-1] + unazad(string[:-1])
