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
def feladat3():
      szoveg = "A Python   egy   nagyszerű,   sokoldalú   nyelv!"
      szokoznelkul = szoveg.strip().lower().split("")
      jelek = [".",",","!","?"]
def feladat4():
  homerseklet = []

for _ in range(14):
  homerseklet.append(random.randint(-5,28))
with open('homerseklet.txt','r',encoding='utf-8') as kifajl:
    szoveg = kifajl.readlines()

szoveglista = szoveg.split(';')
