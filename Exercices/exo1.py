#Créer une classe Gateau
#Ajouter les attributs suivants et les initialiser dans le constructeur : 
# nom gâteau : str
# temps cuisson : int
# liste ingrédients : liste de str
# étapes recettes : lise de str
# nom du créateur : str

class Gateau() :

    def __init__(self, nom_gateau, temps_cuisson, liste_ingredients, etapes_recette, nom_createur):
        self.nom_gateau = nom_gateau
        self.temps_cuisson = temps_cuisson
        self.liste_ingredients = liste_ingredients
        self.etapes_recette = etapes_recette
        self.nom_createur = nom_createur

        
#Ajouter une méthode qui affiche les ingrédients de la recette
    @property
    def affichage_ingredients(self) :
        cpt = 0
        for ing in self.liste_ingredients :
            cpt+=1
            print(f"{cpt} : {ing}")
    
    @property
    def affichage_etapes(self):
        cpt = 0
        for etape in self.etapes_recette :
            cpt+=1
            print(f"{cpt} : {etape}")

    def affichage_recette(self) :
        print("=== Ma recette ===")
        self.affichage_ingredients
        self.affichage_etapes

#Instancier un objet gâteau qui affiche les ingrédients ainsi que les étapes de préparation du gâteau

gateau = Gateau("Crème brûlée", 10, ("Oeufs", "Vanille", "Cassonade", "Sucre", "Crème fraîche" ), ("étape 1", "étape 2", "étape 3"), "Marie-Louise")

gateau.affichage_recette()
