# Napisati regex za provjeru validnosti unosa e-maila. E-Mail mora biti formata 
# ime.prezime@fpmoz.sum.ba
# Nakon toga napisati regex za provjeru eduId koji mora biti formata 
# iprezimeX@sum.ba
# gdje je i prvo slovo imena + prezime.
# X predstavlja bilo koji broj (moze ici u beskonacnost), a taj broj ne mora postojati
# (može biti samo iprezime@sum.ba).
# Od korisnika zatražiti unos maila i eduid te ispisati uspješnost.

import re

def provjera(regex):
    rezultat = None
    while not rezultat:
        unos = input()
        rezultat = re.search(regex, unos)
        if not rezultat:
            print("Neispravan unos, pokušaj ponovo:")
        else:
            break
    return rezultat.string

regex_mail = r'^[a-zA-Z]+\.[a-zA-Z]+@fpmoz\.sum\.ba$'

print("Unesi fakultetski mail (ime.prezime@fpmoz.sum.ba):")
mail = provjera(regex_mail)

pozicija_tocka = mail.find('.')
pozicija_at = mail.find('@')

ime = mail[:pozicija_tocka]
prezime = mail[pozicija_tocka+1:pozicija_at]

regex_id = fr'^{ime[0]}{prezime}\d*@sum\.ba$'

print("\nUnesi eduID (iprezimeX@sum.ba):")
eduid = provjera(regex_id)

print("\nUspješno ste unijeli podatke.")
