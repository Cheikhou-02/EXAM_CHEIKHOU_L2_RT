students = [
    ("Ali" , 12),
    ("Fatou" , 17),
    ("Moussa" , 9),
    ("Awa" , 14),
    ("Ibrahima" , 7)
]

for nom, note in students:
    print(nom, "a eu", note)

note_max = students[0][1]
note_min = students[0][1]

for nom, note in students :
    if note > note_max :
        note_max = note
    if note < note_min:
        note_min = note
        
print("la note maximale est :", note_max)
print("la note minimale est :", note_min)

admis = []
ajournes = []

for nom, note in students:
    if note >= 10:
        admis.append(nom)
    else:
        ajournes.append(nom)
print("Les etudiants admis sont : ", admis)
print("Les etudiants ajournes sont : ", ajournes)