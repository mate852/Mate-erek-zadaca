def gen_parni(granica):
    broj = 0
    while broj < granica:
        yield broj
        broj += 2

def gen_neparni(granica):
    broj = 1
    while broj < granica:
        yield broj
        broj += 2

n = int(input("Unesite gornju granicu: "))

print(f"\nParni brojevi manji od {n}:")
for x in gen_parni(n):
    print(x)

print(f"\nNeparni brojevi manji od {n}:")
for x in gen_neparni(n):
    print(x)
