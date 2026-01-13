# Sukurti du kintamuosius. Jiems priskirti savo mylimo aktoriaus vardą ir
# pavardę kaip stringus (Jonas Jonaitis). Atspausdinti trumpesnį stringą.
import random
from shlex import join

vardas = "Jonas"
pavarde = "Jonaitis"

if len(vardas) < len(pavarde):
    print(vardas)
elif len(pavarde) < len(vardas):
    print(pavarde)
else:
    print("abu vienodo ilgio")

# Sukurti du kintamuosius. Jiems priskirti savo mylimo aktoriaus vardą ir
# pavardę kaip stringus. Vardą atspausdinti tik didžiosiom raidėm, o pavardę
# tik mažosioms. (LEONARDO dicaprio)

vardas = "DE"
pavarde = "Niro"

print(vardas.upper())
print(pavarde.lower())

# Sukurti du kintamuosius. Jiems priskirti savo mylimo aktoriaus vardą ir pavardę kaip
# stringus. Sukurti trečią kintamąjį ir jam priskirti stringą, sudarytą iš pirmų vardo
# ir pavardės kintamųjų reikšmių raidžių. Jį atspausdinti. (LD)

vardas = "De"
pavarde = "Niro"
inicialai = "ini"

print(vardas[0])
print(pavarde[0])
print(f"{vardas[0]}{pavarde[0]}")

# Sukurti du kintamuosius. Jiems priskirti savo mylimo aktoriaus vardą ir pavardę kaip
# stringus. Sukurti trečią kintamąjį ir jam priskirti stringą, sudarytą iš trijų paskutinių
# vardo ir pavardės kintamųjų raidžių. Jį atspausdinti.

a = "Robert"
b = "deNiro"

print(f"{a[3:6]}{b[3:6]}")

# Sukurti kintamąjį su stringu: "An American in Paris". Jame visas “a” (didžiąsias ir
# mažąsias) pakeisti žvaigždutėm “*”.  Rezultatą atspausdinti.

import re

a = "An American in Paris"

beraidziu = re.sub(r"[A-Za-z]", "*", a)

print(beraidziu)

# Sukurti kintamąjį su stringu: "An American in Paris". Jame ištrinti visas balses.
# Rezultatą atspausdinti. Kodą pakartoti su stringais: "Breakfast at Tiffany's",
# "2001: A Space Odyssey" ir "It's a Wonderful Life".

import re

a = "An American in Paris"
b = re.sub(r"[aeiouyAEIOUY]", " ", a)
c = "Breakfast at Tiffany's"
d = re.sub(r"[aeiouyAEIOUY]", " ", c)
e = "2001: A Space Odyssey"
f = re.sub(r"[aeiouyAEIOUY]", " ", e)
g = "It's a Wonderful Life"
h = re.sub(r"[aeiouyAEIOUY]", " ", g)
print(b)
print(d)
print(f)
print(h)


# Stringe, kurį generuoja toks kodas: starWars = "Star Wars: Episode " +
# (" " * random.randint(1, 9)) + str(random.randint(1, 7)) + " - A New Hope"
# Surasti ir atspausdinti epizodo numerį.

starWars = "Star Wars: Episode " + (" " * random.randint(1, 9)) + str(random.randint(1, 7)) + " - A New Hope"

# Sukurk stringą su žodžiu.
#  Atspausdink „Sutampa“, jei pirmoji ir paskutinė raidė vienoda (naudok word[0] ir word[-1]),
# kitaip „Nesutampa“.

a = "aroma"

if a[0] == a[-1]:
    print("su")
else:
    print("ne")

# Sukurk kintamąjį su bet kokiu žodžiu.
#  Atspausdink tą patį žodį, bet visos raidės išskyrus pirmą ir paskutinę turi būti pakeistos į _.
#  Pvz. Python → P____n.


a = "nebepakopusteliaudavome"
print(f"{a[0]}{("_" * ((len(a)-2)))}{a[-1]}")

# Sukurk kintamąjį text = "Man 24 metai". Patikrink, ar stringe yra bent vienas skaitmuo
# (naudok in '0123456789' logiką be ciklų). Jei yra – išvesk „Yra skaičių“, jei ne – „Tik raidės“.

a = "Man 24 metai"

b = "0123456789"

if set(a) & set(b):
    print("yra skaiciu")
else:
    print("tik raides")

# Suskaičiuoti kiek stringe
# "Don't Be a Menace to South Central While Drinking
# Your Juice in the Hood” yra žodžių trumpesnių arba lygių nei 5 raidės. "
# Pakartokite kodą su stringu “Tik nereikia gąsdinti Pietų Centro, geriant sultis pas save kvartale".

a = "Don't Be a Menace to South Central While Drinking Your Juice in the Hood"

zodziai = a.split()
kiekis = 0

for zodis in zodziai:
    if len(zodis) <= 5:
        kiekis += 1

print(kiekis)

b = "Tik nereikia gąsdinti Pietų Centro, geriant sultis pas save kvartale"

zodziai = b.split()
kiekis = 0

for zodis in zodziai:
    if len(zodis) <= 5:
        kiekis += 1

print(kiekis)

# Parašyti kodą, kuris generuotų atsitiktinį stringą iš lotyniškų mažųjų raidžių.
# Stringo ilgis 3 simboliai.

import random

a = "abcdefghijklmnopqrstuvwxyz"
random_string = ""

for _ in range(3):
    random_string += random.choice(a)

print(random_string)

# Parašykite kodą, kuris generuotų atsitiktinį stringą su 10 atsitiktine tvarka
# išdėliotų žodžių, o žodžius generavimui imtų iš 11-me uždavinyje pateiktų dviejų
# stringų. Žodžiai neturi kartotis. (reikės masyvo)


import random

a = "Don't Be a Menace to South Central While Drinking Your Juice in the Hood"
b = "Tik nereikia gąsdinti Pietų Centro, geriant sultis pas save kvartale"

zodziai1 = a.split()
zodziai2 = b.split()

visi_zodziai = zodziai1 + zodziai2

vienenteliai_zodziai = list(set(visi_zodziai))

atsitiktiniai_zodziai = random.sample(vienenteliai_zodziai, 10)

atsakymas = " ".join(atsitiktiniai_zodziai)

print(atsakymas)