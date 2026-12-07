#Ül 2.2 Tase 1
from curses.ascii import isalpha


nimed_kordustega = ["Andrey", "Dima", "Andrey", "Kirill", "Dima", "Tomas"]
unikaalsed_nimed = []
for nimi in nimed_kordustega:
    if nimi not in unikaalsed_nimed:
        unikaalsed_nimed.append(nimi)
print("Nimed ilma kordusteta:", unikaalsed_nimed)

#Ül 2.3 vanused Tase 1
vanused = [16, 18, 21, 17, 25, 19]
suurim_vanus = max(vanused)
vaikseim_vanus = min(vanused)
kogusumma = sum(vanused)
keskmine = kogusumma / len(vanused)

print("Suurim vanus:", suurim_vanus)
print("Väikseim vanus:", vaikseim_vanus)
print("Kogusumma:", kogusumma)
print("Keskmine:", round(keskmine, 2))

#Ül 3 Tase 1
arvud = [18, 19, 32, 41, 52, 12]
print("Lintdiagraam:")
for arv in arvud:
    print("*" * arv)

#Ül 2.1 Tase 2
nimed = []
for i in range(5):
    nimi = input(f"Sisesta {i+1}, nimi: ")
    if nimi.isalpha():
        nimed.append(nimi)
viimane_nimi=nimed[-1]
nimed.sort()
print("Nimed tähestiku järjekorras:", nimed)
print("Viimasena lisatud nimi:", viimane_nimi, "või",nimi)
võimalus=input("Kas soovid mõnda nime muuta? (jah/ei): ").strip().lower()
if võimalus == 'jah':
    print("Eemaldame indeksi järgi")
    nr=int(input("Sisesta indeksi number (1-5): "))
    if 1 <= nr <= len(nimed):
        nimed.pop(nr-1)
        print("Nimekiri pärast eemaldamist: ", nimed)
        nimi=input("Sisesta uus nimi: ")
        if nimi.isalpha():
            nimed.insert(nt-1, nimi)
            print("Nimekiri pärast lisamist:", nimed)
        else:
            print("Uus nimi peab sisaldama ainult tähti.")
    else:
        print("Vale indeks.")
elif võimalus == 'ei':
    print("Nimekiri jäi muutmata:", nimed)
else:
    print("Vale sisend. Nimekiri jäi muutmata:")

#Ül 8 Tase 3
loendid = [
    ['tamm', 'taevas', 'elevant'],
    ['a', 'aa', 'aaa', 'aaaa', 'aaaaa'],
    ['qweasdqweas', 'q', 'rteww', 'ewqqqqq']
]

for sonad in loendid:
    max_len = max(len(s) for s in sonad)
    uus_sonad = []
    for s in sonad: 
        uus_sonad.append(s + "_" * (max_len - len(s)))
    print(uus_sonad)