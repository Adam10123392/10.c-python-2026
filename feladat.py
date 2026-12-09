import random
#1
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

#2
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

#5
with open("diakok.txt", "w", encoding="utf-8") as fajl:
    fajl.write("Kiss Anna;4.5;3.8;5.0\n")
    fajl.write("Nagy Bence;2.0;3.0;2.5\n")
    fajl.write("Toth Eszter;5.0;4.8;4.9\n")
    fajl.write("Szabo David;3.5;3.5;4.0\n")

kituntek = []
with open("diakok.txt", "r", encoding="utf-8") as kifajl:
    for sor in kifajl:
        sor = sor.strip()
        if sor == "":
            continue
        adatok = sor.split(";")
        nev = adatok[0]
        jegyek = [float(x) for x in adatok[1:]]
        atlag = sum(jegyek) / len(jegyek)
        print(f"{nev}: {atlag:.2f}")
        if atlag >= 4.0:
            kituntek.append(nev)

with open("kitunok_es_jok.txt", "w", encoding="utf-8") as kifajl:
    for nev in kituntek:
        kifajl.write(nev + "\n")

#6
alanyok = ["a programozó", "a robot", "a rendszergazda", "a diák"]
allitmanyok = ["ellenőrzi", "frissíti", "elemzi", "újraindítja"]
targyak = ["a szervert", "a forráskódot", "a hálózatot", "az adatbázist"]

mondatok = []
for _ in range(6):
    mondat = (random.choice(alanyok) + " " +
              random.choice(allitmanyok) + " " +
              random.choice(targyak))
    mondat = mondat.capitalize() + "."
    mondatok.append(mondat)

with open("mondatok.txt", "w", encoding="utf-8") as f:
    for mondat in mondatok:
        f.write(mondat + "\n")
        print(mondat)

#7 feladat
with open("naplo.txt", "w", encoding="utf-8") as kifajl:
    kifajl.write("2026-12-01 08:15:02 | INFO | Rendszer elindult\n")
    kifajl.write("2026-12-01 08:17:44 | ERROR | Adatbazis kapcsolat sikertelen\n")
    kifajl.write("2026-12-01 08:20:10 | WARNING | Magas memoriahasznalat\n")
    kifajl.write("2026-12-01 08:22:05 | ERROR | Idotullepes a keresnel\n")

hibak_sorai = []
error_db = 0
warning_db = 0
with open("naplo.txt", "r", encoding="utf-8") as fajl:
    for sor in fajl:
        reszek = sor.split("|")
        if len(reszek) < 3:
            continue
        datum = reszek[0].strip()
        szint = reszek[1].strip()
        uzenet = reszek[2].strip()
        if szint == "ERROR":
            error_db += 1
            hibak_sorai.append(f"{datum} | {szint} | {uzenet}")
        elif szint == "WARNING":
            warning_db += 1

for hiba in hibak_sorai:
    print(hiba)

with open("hibanaplo.txt", "w", encoding="utf-8") as f:
    for hiba in hibak_sorai:
        f.write(hiba + "\n")

print("ERROR sorok száma:", error_db)
print("WARNING sorok száma:", warning_db)

#8 feladat
with open("szoveg.txt", "w", encoding="utf-8") as kifajl:
    kifajl.write("A programozás ma már minden iskolában fontos téma. "
            "A diákok sokat tanulnak a Python nyelvről. "
            "Ki ne szeretné, ha a számítógép megoldaná a feladatokat? "
            "A programozás türelmet és sok gyakorlást igényel. "
            "Aki gyakorol, az gyorsan fejlődik!")

with open("szoveg.txt", "r", encoding="utf-8") as fajl:
    szoveg = fajl.read().lower()

for jel in ",.!?":
    szoveg = szoveg.replace(jel, "")

szavak = szoveg.split()

keresett = input("Keresett szó: ").lower()
print(f"A(z) '{keresett}' {szavak.count(keresett)}x fordul elő.")

hosszu = [szo for szo in szavak if len(szo) >= 6]

egyedi = []
for szo in hosszu:
    if szo not in egyedi:
        egyedi.append(szo)

print("Legalább 6 betűs szavak:", hosszu)
print("Egyedi szavak:", egyedi)

#9 feladat

nyero_szamok = random.sample(range(1, 91), 5)
nyero_szamok.sort()

tippek = []
while len(tippek) < 5:
    bevitel = input(f"{len(tippek) + 1}. tipp (1-90): ")
    if not bevitel.isdigit():
        print("Egész számot adj meg!")
        continue
    tipp = int(bevitel)
    if tipp < 1 or tipp > 90:
        print("A szám 1 és 90 között legyen!")
    elif tipp in tippek:
        print("Ezt a számot már megadtad!")
    else:
        tippek.append(tipp)

talalatok = []
for tipp in tippek:
    if tipp in nyero_szamok:
        talalatok.append(tipp)

print("Nyerőszámok:", nyero_szamok)
print("Tippjeid:", tippek)
print("Találatok száma:", len(talalatok), talalatok)

with open("sorsolas.txt", "w", encoding="utf-8") as kifajl:
    kifajl.write("Nyerőszámok: " + ", ".join(str(x) for x in nyero_szamok) + "\n")
    kifajl.write("Tippek: " + ", ".join(str(x) for x in tippek) + "\n")
    kifajl.write("Találatok száma: " + str(len(talalatok)) + "\n")

# 10 feladat

with open("keszlet.txt", "w", encoding="utf-8") as kifajl:
    kifajl.write("alma,12,450\n")
    kifajl.write("korte,4,600\n")
    kifajl.write("szilva,30,300\n")
    kifajl.write("dio,5,2500\n")

keszlet = []
with open("keszlet.txt", "r", encoding="utf-8") as fajl:
    for sor in fajl:
        sor = sor.strip()
        if sor == "":
            continue
        nev, db, ar = sor.split(",")
        keszlet.append([nev, int(db), int(ar)])

osszertek = 0
for nev, db, ar in keszlet:
    ertek = db * ar
    osszertek += ertek
    print(f"{nev}: {db} db, {ar} Ft/db, összesen {ertek} Ft")
print("Teljes raktárkészlet értéke:", osszertek, "Ft")

for termek in keszlet:
    if termek[1] >= 5:
        termek[1] -= 5
    else:
        print(f"{termek[0]}: nem elegendő a készlet a levonáshoz.")

with open("keszlet_frissitett.txt", "w", encoding="utf-8") as a:
    for nev, db, ar in keszlet:
        a.write(f"{nev},{db},{ar}\n")