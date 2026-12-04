import random

r1ndom = []

for i in range(20):
    r1ndom.append(random.randint(1,100))

paroszamok = []
harommaloszthato = []
for i in r1ndom:
    if i % 2 == 0:
        paroszamok.append(i)
        if i % 3 == 0:
            harommaloszthato.append(i)

print(f"páros számok listanak hossza:{len(paroszamok)}\nA harommal oszthatok lista hossza{len(harommaloszthato)}")

if len(paroszamok) > len(harommaloszthato):
    print("A parosszamok listaja hoszabb")
elif len(paroszamok) < len(harommaloszthato):
    print("A harommaloszthatoak listaja hoszabb")
else:
    print("A ket lista egyenlo")

jelszo = input("Add meg a jelszavad:")
hibak = []
if not len (jelszo) >= 8:
   hibak.append("Nem a jelszonak 8 karakter kell lennie")
if " " in jelszo:
   hibak.append("van szokoz")
vanszam = False
vannagybetu = False
for i in jelszo:
        if i.isdigit():
            vanszam = True
if i.isupper():
            vannagybetu = True
if not vannagybetu:
        hibak.append("Nincs benne nagybetu")
if not vanszam:
        hibak.append("nincs benne szám")
if len(hibak) == 0:
  print("erős jelszó")

else:
  print(*hibak)
#3.feladat
szoveg = "A Python   egy   nagyszerű,   sokoldalú   nyelv!"

szoveg = szoveg.strip()
szavak = szoveg.split()          

tiszta_szavak = []
for szo in szavak:
    for jel in ".,!?":
        szo = szo.replace(jel, "")
    tiszta_szavak.append(szo.lower())

hosszu_szavak = 0
for szo in tiszta_szavak:
    if len(szo) > 5:
        hosszu_szavak += 1

print("Tisztított szavak:", tiszta_szavak)
print("5 karakternél hosszabb szavak száma:", hosszu_szavak)

# 4. feladat
homersekletek = [random.randint(-5, 28) for _ in range(14)]

with open("homerseklet.txt", "w", encoding="utf-8") as kifajl:
    kifajl.write(";".join(str(h) for h in homersekletek))

with open("homerseklet.txt", "r", encoding="utf-8") as fajl:
    sor = fajl.read().strip()

adatok = [int(x) for x in sor.split(";")]

fagyos = 0
for i in adatok:
    if i < 0:
        fagyos += 1

atlag = sum(adatok) / len(adatok)

print("Hőmérsékletek:", adatok)
print("Fagyos napok száma:", fagyos)
print(f"Átlaghőmérséklet: {atlag:.2f}")