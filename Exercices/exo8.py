# Exercice

# 1. Créer une classe Personne, contenant le nom de la personne, son prénom, son
# numéro de téléphone et son email. Une méthode __str__ pour afficher les données
# de la personne.
# 2. Créer une classe Travailleur , qui hérite de la classe Personne et étend avec les
# attributs nom d’entreprise, adresse entreprise et téléphone professionnel. Une
# méthode __str__ pour afficher les données et qui réutilise celle de Personne.
# 3. Créer une classe Scientifique qui hérite de la classe Travailleur et étend avec les
# attributs de type list disciplines (physique, chimie, mathématique, ...) et types du
# scientifique (théorique, expérimental, informatique...) Une méthode __str__ pour
# afficher les données et qui réutilise celle de Travailleur.

class Personne():
    def __init__(self, nom, prenom, telephone):
        self.nom = nom
        self.prenom = prenom
        self.telephone = telephone

    def __str__(self):
        return (f"Nom : {self.nom}, Prénom : {self.prenom}, Téléphone : {self.telephone}")

class Travailleur(Personne):
    def __init__(self, nom, prenom, telephone, nom_entreprise, adresse_entreprise, telephone_professionnel):
        super().__init__(nom, prenom, telephone)
        self.nom_entreprise = nom_entreprise
        self.adresse_entreprise = adresse_entreprise
        self.telephone_professionnel = telephone_professionnel
    
    def __str__(self):
        return super().__str__() + (f"Nom de l'entreprise : {self.nom_entreprise}, Adresse de l'entreprise : {self.adresse_entreprise}, Téléphone professionnel : {self.telephone_professionnel}")
        
