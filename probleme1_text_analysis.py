# Programme python demande a l'utilisateur d'entre une  phrase

phrase = input("Entre une phrase de votre choix")

# Puis convertir la phrase en minuscules

phrase_minuscule = phrase.lower

# Découper la phrase en une liste de mots

mots = phrase_minuscule.split()

# Affiche les nombre total de mot

nombre_mot = len(mots)
print(f"Le nombre total de mots de la phrase :{nombre_mot}")

# Trouvez et affichez le mot le plus long

mot_long =""
for mot in mots:
    if len(mot) > len(mot_long):
        mot_long = mot

print(f"Le mot le plus long est : {mot_long}")

# Le nombre total de voyelles dans la phrase 

voyelles = "aeiouy"
nombre_voyelles = 0
for caract in phrase_minuscule:
    if caract in voyelles:
        nombre_voyelles += 1

print(f"Le nombre total de voyelles dans la phrase est : {nombre_voyelles}")

# Construire une nouvelle phrase dans laquelle : les mots de longueur paires sont convertis en majuscule

new_phrase = []
for mot in mots:
    if len(mot) % 2 == 0:
        new_phrase.append(mot.upper())
    else:
        len(mot) % 2 != 0
        new_phrase.append(mot)
    

        