from data_studenten import studenten

# Wegschrijven naar een tekstbestand als datastrings

"""with open("studenten_data.txt", "w") as bestand:
    for student in studenten:
        datastring = ", ".join(str(waarde) for waarde in student)
        bestand.write(datastring + "\n")"""

def lees_studentenbestand(pad_naar_bestand):
    studenten = []
    with open(pad_naar_bestand, "r") as bestand:
        for regel in bestand:
            waarden = regel.strip().split(", ")
            studenten.append(waarden)
    return studenten

# Voorbeeld van gebruik:
studenten_data = lees_studentenbestand("studenten_data.txt")
for student in studenten_data:
    print(student)