from abc import ABC, abstractmethod

#Pour créer une classe abstraite/interface, il nous faut hériter de la classe ABC  du module abc
#Toutes les classes qui hériteront de la classe abstraite seront obligées de définir les méthodes absraites

class Dinosaure(ABC) :

    #Nous pouvons définir un constructeur dans la classe abstraite pour obtenir des attributs de base, mais elle ne sera pas utilisée directement, mais uniquement par ses enfants. 
    def __init__(self, couleur, nom):
        self.couleur = couleur
        self.nom = nom
        
    #une classe abstraite peut définir des méthodes d'instance afin que tous ses enfants la possède
    def manger(self) :
        print("Miammm")

    #cette méthode abstraite n'a pas besoin de contenu vu que son but n'est pas d'être utilisé dans cette classe. Cependant, elle devra être redéfinie et utilisée dans les classes enfants
    @abstractmethod
    def crier(self) :
        pass

#en héritant de la classe abstraite, on est forcé d'implémenter les méthodes abstraites de celle-ci
class Raptor(Dinosaure) :
    pass

    def __init__(self, couleur, nom, plume):
        super().__init__(couleur, nom)
        self.plume = plume

    #je peux, comme pour un héritage standard, redéfinir les méthodes d'instances (non obligatoire)
    def manger(self) :
        super().manger()
        print("MiamMiam")

    #Nous devons redéfinir cette mathode abstraite sous peine d'avoir une erreur
    def crier(self) :
        print("Warrrrrr")

    def __str__(self):
        return "Je suis un raptor"


#dinosaure = Dinosaure("Vert", "Stego") # erreur car la classe Dinosaure est abstraite et possède des méthodes abstraites
raptor = Raptor("Vert", "Raptor", "48") # si on ne redéfinit pas crier, la classe Raptor ne pourra pas être instanciée.
raptor.crier()
raptor.manger()