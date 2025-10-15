from tabulate import tabulate

programmeurs = {
    "Jan": ["Python", "Java", "SQL"],
    "Els": ["Python", "Php", "SQL"],
    "Frank": ["C++", "Cobol"],
    "Marleen": ["HTML", "CSS", "Javascript"]
}

def toon_tabel():
    data = []
    for prog, talen in programmeurs.items():
        record = [prog, ", ".join(talen)]
        data.append(record)
    header = ["naam", "talen"]
    tabel = tabulate(data, headers=header, tablefmt="fancy_grid", showindex=True)
    print(tabel)

def voeg_programmeur_toe():
    naam = input("Geef de naam van de nieuwe programmeur: ").strip()
    if naam not in programmeurs:
        programmeurs[naam] = []
        print(f"Programmeur '{naam}' is toegevoegd.")
    else:
        print(f"Programmeur '{naam}' bestaat al.")
    toon_tabel()

def voeg_taal_toe_aan_programmeur():
    toon_tabel()
    try:
        index = int(input("Geef de index van de programmeur: "))
        taal = input("Geef de taal die je wil toevoegen: ").strip()
        naam = list(programmeurs.keys())[index]
        if taal not in programmeurs[naam]:
            programmeurs[naam].append(taal)
            print(f"Taal '{taal}' toegevoegd aan '{naam}'.")
        else:
            print(f"'{naam}' kent '{taal}' al.")
    except (IndexError, ValueError):
        print("Ongeldige invoer.")
    toon_tabel()

def verwijder_taal_van_programmeur():
    toon_tabel()
    try:
        index = int(input("Geef de index van de programmeur: "))
        taal = input("Geef de taal die je wil verwijderen: ").strip()
        naam = list(programmeurs.keys())[index]
        if taal in programmeurs[naam]:
            programmeurs[naam].remove(taal)
            print(f"Taal '{taal}' verwijderd van '{naam}'.")
        else:
            print(f"'{naam}' kent '{taal}' niet.")
    except (IndexError, ValueError):
        print("Ongeldige invoer.")
    toon_tabel()

# Voorbeeldmenu
def menu():
    while True:
        print("\n--- MENU ---")
        print("1. Toon tabel")
        print("2. Voeg programmeur toe")
        print("3. Voeg taal toe aan programmeur")
        print("4. Verwijder taal van programmeur")
        print("5. Stop")
        keuze = input("Maak een keuze (1-5): ").strip()
        if keuze == "1":
            toon_tabel()
        elif keuze == "2":
            voeg_programmeur_toe()
        elif keuze == "3":
            voeg_taal_toe_aan_programmeur()
        elif keuze == "4":
            verwijder_taal_van_programmeur()
        elif keuze == "5":
            print("Programma gestopt.")
            break
        else:
            print("Ongeldige keuze.")

menu()