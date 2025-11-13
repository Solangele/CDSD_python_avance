from enum import Enum, auto

class Couleur(Enum):
    ROUGE = 1
    VERT = 2
    BLEU = 3

print(Couleur.ROUGE) # Couleur.ROUGE
print(Couleur.ROUGE.name) # ROUGE
print(Couleur.ROUGE.value) # 1

for c in Couleur:
    print(c)
# Couleur.ROUGE
# Couleur.VERT
# Couleur.BLEU

if 1 in Couleur:
    print("Nous avons la couleur rouge") # Nous avons la couleur rouge

class Jours(Enum):
    LUNDI = "Lundi"
    MARDI = "Mardi"
    MERCREDI = "Mercredi"

print(Jours.MARDI.value) # Mardi
print(list(Jours)) # [<Jours.LUNDI: 'Lundi'>, <Jours.MARDI: 'Mardi'>, <Jours.MERCREDI: 'Mercredi'>]

if "Mardi" in Jours:
    print("Mardi est présent !") # Mardi est présent !

class Statut(Enum):
    EN_ATTENTE = auto()
    EN_COURS = auto()
    TERMINE = auto()

print(list(Statut)) # [<Statut.EN_ATTENTE: 1>, <Statut.EN_COURS: 2>, <Statut.TERMINE: 3>]
