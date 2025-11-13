# Exercice bonus - class (Chenil)
# Objectifs
# Créer un classe Chien possédant les attributs suivants : nom, age, race
# Cette classe possédera un méthode afficher_chien (Il présentera le chien: nom, age, race)
# Créer une liste de chiens (elle peut contenir des chiens de bases)
# Créer un IHM (menu), qui demandera à l'utilisateur :
# print("=== MENU PRINCIPAL ===")
# print("1. Voir les chiens")
# print("2. Ajouter un chien")
# print("3. Retirer un chien")
# print("4. Ajouter un an aux chiens")
# print("0. Quitter")

class Chien() : 
    def __init__(self, nom, age, race):
        self.nom = nom
        self.age = age
        self.race = race

    @property
    def age(self) : 
        return self.age
    
liste_chiens = [Chien("Rantanplan", 6, "Setter"), Chien("Pluto", 5, "Dog Allemand"), Chien("Dingo", 8, "Labrador")]
