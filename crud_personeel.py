from data_personeel import data,colums
from tabulate import tabulate

def toon_personeel():
    #toont
    tabel = tabulate(data,headers=colums,showindex=True)
    print(tabel)

def voeg_personeel_toe():

    record = [(input(f"geef een waarde voor {colom}: ")) for colom in colums ]
    data.append(record)
    print(f"record is toegevoegd")

def verwijder_personeel_lid():
        toon_personeel()
        index = int(input("Index van het personeelslid die je wilt verwijderen: "))
        verwijderd = data.pop(index)
        print("personeelslid is verwijderd")

def wijzig_naam():
    toon_personeel()
    index = int(input("Index van de personeel wiens naam je wilt wijzigen: "))
    nieuwe_naam = input("Nieuwe naam: ")
    data[index][0] = nieuwe_naam

def wijzig_functie():
    toon_personeel()
    index = int(input("Index van de leerling wiens functie je wilt wijzigen: "))
    nieuwe_functie = input("Nieuwe functie: ")
    data[index][5] = nieuwe_functie

def sorteer_op_naam_az():
    # Sorteer de data op naam (eerste kolom)
    gesorteerd = sorted(data, key=lambda x: x[0].lower())
    print(tabulate(gesorteerd, headers=colums, showindex=True))

def toon_afdelingen():
    # Toon unieke afdelingen, gesorteerd alfabetisch
    afdelingen = sorted({record[colums.index("Afdeling")] for record in data})
    print("Unieke afdelingen:")
    for afdeling in afdelingen:
        print(f"- {afdeling}")


def toon_iedereen_van_afdelingen():
    # Vraag naar een afdeling en toon wie erin zit
    afdelingen = sorted({record[colums.index("Afdeling")] for record in data})
    print("Beschikbare afdelingen:")
    for afdeling in afdelingen:
        print(f"- {afdeling}")

    gekozen_afdeling = input("Geef de naam van de afdeling waarvan je de personeelsleden wilt zien: ")

    leden = [record for record in data if record[colums.index("Afdeling")].lower() == gekozen_afdeling.lower()]

    if leden:
        print(f"\nPersoneelsleden in afdeling '{gekozen_afdeling}':")
        print(tabulate(leden, headers=colums, showindex=True))
    else:
        print(f"Geen personeelsleden gevonden in afdeling '{gekozen_afdeling}'.")



def toon_met_loon_hoger_dan():
    # Toont iedereen met een loon hoger dan de ingevoerde waarde
    try:
        loon_grens = int(input("Geef een loonbedrag in (alleen cijfers): "))
    except ValueError:
        print("Ongeldige invoer. Geef een numerieke waarde in.")
        return

    loon_index = colums.index("Loon")
    gefilterd = [record for record in data if int(record[loon_index]) > loon_grens]

    if gefilterd:
        print(f"\nPersoneelsleden met een loon hoger dan €{loon_grens}:")
        print(tabulate(gefilterd, headers=colums, showindex=True))
    else:
        print(f"Geen personeelsleden gevonden met een loon hoger dan €{loon_grens}.")
