#Pour créer une classe, il faut utiliser le mot clé class suivi du nom de la classe
#Par convention les noms des classes commencent toujour par une majuscule
class Chien() :
    #pour créer un objet à partir de notre classe, il faudra passer par son constructeur définit par __init__(self)
    #En passant des paramètres à cette méthode, on peut les placer dans notre objet
    def __init__(self, nom, age, race):
        self.nom = nom
        self.age = age
        self.race = race
    
    #Pour créer une méthode, nous devons suivre la même syntaxe qu'une fonction, hormuis que celle-ci possède un premier paramètre self (obligatoire)
    def aboyer(self, texte) :
        print(f"{self.nom} aboie sur {texte}")

#Pour créer une instance de notre classe, il nous faut faire appel au constructeur (nom_classe(paramètres))
chien = Chien("Idefix", 3, "White terrier")
print(chien) #<__main__.Chien object at 0x000001968E6D86E0>

#Pour accéder aux attributs de l'objet, on se sert de la notation nom_instance.nom_attribut
print(chien.nom, chien.age, chien.race) #Idefix 3 White terrier

#Pour appeler une méthode, nous utilisons la syntaxe nom_instance.nom_methode(paramètres)
chien.aboyer("le facteur !")

#Nous pouvons créer autant de chien que nous le souhaitons à partir de notre classe
chien_2 = Chien("Pluto", 4, "Setter")
print(f"Nom du deuxième chien {chien_2.nom}")