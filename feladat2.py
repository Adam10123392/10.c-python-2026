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
szam = 1
def paros_e(szam):
    paros_e()
paros = True
paratlan = False
if szam % 2 == 0:
       print("Páros")
else:
    print("Páratlan")

#4
'''bevasarololista = []
with open("bevasarlolista.txt", "r", encoding="utf-8") as fajl:
    for sor in fajl:
        tiszta_sor = sor.strip()
bevasarololista.append(int(bevasarololista))
print("Ennyi termék van a listában:", tiszta_sor)
'''
#classroom 1
eletkor = int(input("Hány éves vagy?"))
if eletkor < 6 and eletkor < 0:
    print("Ingyenes")
elif eletkor >= 6 and eletkor <= 18:
    print("Az ár:1500 Ft")
elif eletkor > 18:
    print("Az ár:3000ft")
else:
    print("Hibás életkor")

#classroom 2
jelszo = str(input("Adj meg egy jelszavát:"))

if jelszo >= 8 and jelszo == '#' or '!' :
    print("Megfelelő")
else:
    print("Túl gyenge")