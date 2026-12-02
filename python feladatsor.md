# Python gyakorló feladatok (10. évfolyam – Technikum)

**Témakörök:** változók, elágazások (`if/elif/else`), listák, véletlenszám-generálás (`random`), szövegfeldolgozás, `split()`, fájlműveletek.

---

### 1. feladat – Véletlenszám-szűrő
**Témakörök:** változók, `random`, feltételek, lista

Generálj **20 darab** véletlen egész számot a **`[1, 100]`** zárt intervallumból, és tárold őket egy listában!
* Hozz létre két új listát: az egyikbe a **páros**, a másikba a **3-mal osztható** számok kerüljenek (egy szám mindkét listában szerepelhet).
* Írd ki a két lista hosszát (elemszámát) és a legnagyobb elemüket.
* Ha a páros számok listája hosszabb, írd ki: `"Több a páros szám."`, egyébként `"Nem több a páros szám."`.

---

### 2. feladat – Jelszóerősség-ellenőrző
**Témakörök:** szövegfeldolgozás, feltételek, lista

Kérj be a felhasználótól egy jelszót! Vizsgáld meg a szöveget, és tárold a hibákat egy `hibak` nevű listában:
* Legalább **8 karakter** hosszú legyen (`len()`).
* Tartalmazzon **legalább egy számjegyet** (`isdigit()`).
* Tartalmazzon **legalább egy nagybetűt** (`isupper()`).
* Ne tartalmazzon **szóközt** (`" " in jelszo`).

Ha a `hibak` lista üres, írd ki: `"Erős jelszó!"`. Ha nem üres, írd ki a hiányosságokat soronként a listából.

---

### 3. feladat – Szöveg tisztítása és szavakra bontása
**Témakörök:** `split()`, szövegfeldolgozás, lista

Adott a következő mondat egy változóban:
```python
szoveg = "  A Python   egy   nagyszerű,   sokoldalú   nyelv!  "
```
* Távolítsd el a szélső felesleges szóközöket (`strip()`).
* Bontsd szavakra a szöveget a `split()` metódussal úgy, hogy a többszörös szóközök ne okozzanak üres elemeket.
* Tisztítsd meg a szavakat a leggyakoribb írásjelektől (`.,!?`), és alakítsd őket kisbetűssé.
* Írd ki a tisztított szavak listáját, valamint azt, hogy hány **5 karakternél hosszabb** szó van benne.

---

### 4. feladat – Napi hőmérsékletek fájlba és fájlból
**Témakörök:** `random`, fájlműveletek, `split()`, lista

Generálj **14** véletlen napi maximum-hőmérsékletet **`[-5, 28]`** között (egész számok), és írd ki őket a `homerseklet.txt` fájlba **egy sorba, pontosvesszővel (`;`) elválasztva**!
* Ezután olvasd be a `homerseklet.txt` fájlt.
* A sort a `split(";")` segítségével alakítsd át **egész számokból álló listává** (`int()`).
* Számold ki és írd ki a fagyos napok (`0` fok alatti) számát és az átlaghőmérsékletet két tizedesjegyre kerekítve.

---

### 5. feladat – CSV-szerű sorok feldolgozása
**Témakörök:** `split()`, fájlműveletek, lista, feltételek

Hozz létre egy `diakok.txt` fájlt az alábbi tartalommal (vagy írasd ki programból az első lépésben):
```text
Kiss Anna;4.5;3.8;5.0
Nagy Bence;2.0;3.0;2.5
Toth Eszter;5.0;4.8;4.9
Szabo David;3.5;3.5;4.0
```
* Olvasd be a fájlt soronként. Minden sort tisztíts meg a sortöréstől (`strip()`), majd bontsd fel a `";"` mentén `split(";")` segítségével.
* Az első elem a név, a többi a jegyek (lebegőpontos számokká – `float()` – kell alakítani őket).
* Számold ki minden diák átlagát, és írd ki a képernyőre.
* Gyűjtsd ki egy listába azoknak a nevét, akiknek az átlaga **legalább 4.0**, és mentsd el őket a `kitunok_es_jok.txt` fájlba, mindegyiket külön sorba.

---

### 6. feladat – Véletlen mondatgenerátor
**Témakörök:** `random`, lista, szövegfeldolgozás, fájlműveletek

Hozz létre három listát:
```python
alanyok = ["a programozó", "a robot", "a rendszergazda", "a diák"]
allitmanyok = ["ellenőrzi", "frissíti", "elemzi", "újraindítja"]
targyak = ["a szervert", "a forráskódot", "a hálózatot", "az adatbázist"]
```
* Generálj **6** véletlen mondatot úgy, hogy minden mondatrészhez véletlenszerűen választasz (`random.choice()`).
* A mondat első betűje legyen **nagybetű** (`capitalize()`), és ponttal (`"."`) végződjön.
* Mentsd el a 6 mondatot a `mondatok.txt` fájlba (soronként egy mondat).

---

### 7. feladat – Naplófájl szűrése
**Témakörök:** fájlműveletek, `split()`, feltételek, szövegfeldolgozás

Tételezzük fel, hogy van egy `naplo.txt` fájlod, amelynek sorai ilyen formátumúak:
```text
2026-12-01 08:15:02 | INFO | Rendszer elindult
2026-12-01 08:17:44 | ERROR | Adatbazis kapcsolat sikertelen
2026-12-01 08:20:10 | WARNING | Magas memoriahasznalat
2026-12-01 08:22:05 | ERROR | Idotullepes a keresnel
```
* Írd meg a programot, amely először létrehozza a fenti mintával a `naplo.txt` fájlt, majd beolvassa.
* Bontsd fel a sorokat a `"|"` karakter mentén (`split("|")`), és távolítsd el a felesleges szóközöket (`strip()`).
* Az összes `ERROR` szintű bejegyzést írd ki a képernyőre, és mentsd el őket a `hibanaplo.txt` fájlba.
* Számold meg és írd ki, hány `ERROR` és hány `WARNING` sor volt.

---

### 8. feladat – Szógyakoriság szövegfájlból
**Témakörök:** fájlműveletek, `split()`, szövegfeldolgozás, lista

Hozz létre egy `szoveg.txt` fájlt egy legalább 4–5 mondatos rövid bekezdéssel (például iskolai vagy technológiai témában).
* Olvasd be a fájl teljes tartalmát, alakítsd kisbetűssé, és távolítsd el belőle a vesszőket, pontokat, felkiáltó- és kérdőjeleket.
* Bontsd szavakra (`split()`).
* Kérj be a felhasználótól egy keresett szót (kisbetűsítve is kezeld), és számold meg, hányszor fordul elő a listában.
* Készíts egy listát a **legalább 6 betűs** szavakról, és írd ki az egyedi szavakat (ismétlés nélkül, például `if szo not in egyedi:`).

---

### 9. feladat – Lottószám-szimulátor és találatszámláló
**Témakörök:** `random`, lista, feltételek, fájlműveletek

* Generálj **5 különböző** véletlen számot **`[1, 90]`** között (`random.sample(range(1, 91), 5)`), ez lesz a `nyero_szamok` lista. Rendezd növekvő sorrendbe (`sort()`).
* Kérj be a felhasználótól **5 darab `[1, 90]` közötti** tippet egy `tippek` listába (ha a felhasználó már beírt számot ad meg, vagy `1`-nél kisebb / `90`-nél nagyobb számot, jelezd és kérj be másikat).
* Számold meg, hány találat lett, és írd ki az eltalált számokat is.
* Mentsd el a sorsolás eredményét (nyerőszámok, tippek, találatok száma) a `sorsolas.txt` fájlba.

---

### 10. feladat – Raktárkészlet-kezelő fájllal
**Témakörök:** fájlműveletek, `split()`, lista, feltételek

Hozz létre egy `keszlet.txt` fájlt, amelyben minden sor egy termék adata: `termeknev,mennyiseg,egysegar` (pl. `alma,12,450`).
* Olvasd be a fájlt, és minden sorból hozz létre egy részlistát (`[nev, db, ar]`), ezekből pedig egy fő listát (`keszlet`).
* Írd ki az összes termék nevét, mennyiségét, egységárát és a soronkénti összértéket (`mennyiseg * egysegar`).
* Számold ki a teljes raktárkészlet összértékét.
* Csökkentsd **5 darabbal** azoknak a termékeknek a készletét, amelyekből legalább 5 darab van (ha kevesebb, írd ki, hogy nem elegendő a készlet a levonáshoz), majd írd vissza a frissített adatokat a `keszlet_frissitett.txt` fájlba ugyanolyan vesszős (`","`) formátumban.

---

### Gyakorlati tippek a megoldáshoz
* **Fájlkezelés:** Mindig használd a `with open("fajlnev.txt", "r", encoding="utf-8")` és `with open("fajlnev.txt", "w", encoding="utf-8")` szerkezetet az ékezetes karakterek és a fájlok automatikus lezárása érdekében.
* **Hibakeresés:** Érdemes először `print()` segítségével ellenőrizni a `split()` és `strip()` után kapott listákat, hogy jól látszódjanak az esetleges felesleges szóközök vagy sortörések (`\n`).