'''
Koristeći listu imena iz prethodnog zadatka svakom studentu generirati nasumičnu ocjenu od 1 do 5.
Prebrojati u rječnik koliko ima kojih ocjena.
Izračunati postotak prolaznosti. (sve ocjene veće od 1)
'''

import random

imena = ["Ana", "Marko", "Ivana", "Petar", "Lana", "Dario", "Nina", "Luka", "Maja", "Karlo"]
rezultati = {}
statistika = {}
polozili = 0
ukupno = len(imena)


for ime in imena:
    ocjena = random.randint(1, 5)
    rezultati[ime] = ocjena

print("Rezultati studenata:")
for ime in rezultati:
    print(ime, ":", rezultati[ime])


for ocjena in rezultati.values():
    if ocjena not in statistika:
        statistika[ocjena] = 0
    statistika[ocjena] += 1

print("\nStatistika ocjena:", statistika)



for ocjena in rezultati.values():
    if ocjena > 1:
        polozili += 1

postotak = polozili / ukupno * 100
print("\nPostotak prolaznosti:", round(postotak, 2), "%")

