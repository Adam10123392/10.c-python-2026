import random
#1
mondat = input("Adj meg egy mondatot:")
print("nagybetusek", mondat.upper)
print("Karakterek száma:",len(mondat))

kisbetus = mondat.lower()
edarab = 0
for betu in kisbetus:
    if betu == "e":
        edarab += 1
print("Az 'e' betűk száma:", edarab)

#2
homersekletek = []
for i in range(15):
    homersekletek.append(random.randint(-10, 10))
print("Hőmérsékletek:", homersekletek)

fagyos_nap = 0
for h in homersekletek:
    if h < 0:
        fagyos_nap += 1

print("fagyos napok száma", fagyos_nap)
print("Legalacsonyabb homerseklet", min(homersekletek))
print("legmagasabb hőmérsékletet", max(homersekletek))

#3
def paros_e(szam):
    if szam % 2 == 0:
        return True
    else:
        return False
print(paros_e(8))
print(paros_e(7))

#4
bevasarololista = []

with open("bevasarlolista.txt", "r", encoding="utf-8") as fajl:
    for sor in fajl:
        tiszta_sor = sor.strip()
        bevasarololista.append(tiszta_sor)

print("Ennyi termék van a listában:", len(bevasarololista))

bevasarololista.sort()

with open("rendezett_lista.txt", "w", encoding="utf-8") as fajl:
    for termek in bevasarololista:
        print(termek, file=fajl)
#classroom 1
eletkor = int(input("Hány éves vagy?"))
if eletkor <0:
    print("hibás életkor")
elif eletkor < 6:
    print("Ingyenes")
elif eletkor >= 6 and eletkor <= 18:
    print("Az ár:1500 Ft")
elif eletkor > 18:
    print("Az ár:3000ft")
else:
    print("Hibás életkor")

#classroom 2
jelszo = input("Adj meg egy jelszót: ")

if len(jelszo) >= 8 and ("#" in jelszo or "!" in jelszo):
    print("Megfelelő")
else:
    print("Túl gyenge")

# classroom 3
szo = input("Írj be egy szót vagy mondatot: ")

maganhangzok = "aeiouAEIOU"
darab = 0

for betu in szo:
    if betu in maganhangzok:
        darab += 1

print("Magánhangzók száma:", darab)

#classroom 4
jegyek = []
for i in range(5):
    jegy = int(input("Adj meg egy osztályzatot: "))
    jegyek.append(jegy)

print("Jegyek:", jegyek)

atlag = sum(jegyek) / len(jegyek)
print("Átlag:", round(atlag, 2))

otos = 0

for jegy in jegyek:
    if jegy == 5:
        otos += 1

print("Ötösök száma:", otos)
#classroom 5
import random

dobasok = []

for i in range(20):
    eredmeny = random.choice(["fej", "írás"])
    dobasok.append(eredmeny)

print("Dobások:", dobasok)

fej_db = 0

for eredmeny in dobasok:
    if eredmeny == "fej":
        fej_db += 1

print("Fejek száma:", fej_db)