#La liste suivante represente les notes des Etudiants

students = [
    ("Ali", 12),
    ("Fatou", 17),
    ("Moussa", 9),
    ("Awa", 14),
    ("Ibrahima", 7)
]

# Affichage de tous les etudiants avec leurs notes

print("La liste des etudiants avec leurs notes")
for nom , note in students :
    print(f"{nom} : {note}")

print()

# Calculer et affiche  de la moyenne de la classe

notes_totale = 0
for nom , note in students:
    notes_totale += note
moyenne = notes_totale / len(students)
print(f"La moyenne de la classe :", {moyenne})

# Calcule et affiche la note maximale

max_note = students[0][1]
for nom, note in students:
    if note > max_note:
        max_note = note

print(f"La note maximal est : {max_note}")

# Calcule et affiche la note maximale

min_note = students[0][1]
for nom, note in students:
    if note < min_note:
        min_note = note
    
print(f"La note minimale est de : {min_note}")

print()

# La liste des etudiants admis avec la (note >=10)

print("La liste des etudiants admis avec la (note >=10) :")
etudiants_admis = []
for nom, note in students:
    if note >=10:
        etudiants_admis.append(nom)
for nom in etudiants_admis:
    print(nom)

print()

# La liste des etudiants ajournés avec la (note < 10)

print("La liste des etudiants ajournés avec une (note < 10) :")
etudiants_ajournes = []
for nom, note in students:
    if note < 10:
        etudiants_ajournes.append(nom)
for nom in etudiants_ajournes:
    print(nom)

print()




