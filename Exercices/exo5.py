# Forme (abstraction)
# Exercice : Créez une classe abstraite Forme représentant une forme géométrique. Elle aura un attribut nom qui stockera le nom de la forme. Elle possédera également les méthodes suivantes :

# calculer_aire() (abstraite) qui calcul l'aire de la forme.
# calculer_perimetre() (abstraite) qui calcul son périmètre.
# infos() qui donnera les informations de la forme.
# Vous créerai ensuite 2 classe qui héritent de Forme :

# Rectangle, avec les attributs longueur et largeur
# Cercle, avec l'attribut rayon
# Puis vous implémenterai les méthodes en conséquences.

# Enfin créez un objet rectangle et un objet cercle à l'aide de leur constructeur puis affichez leur infos (nom, propriété, perimetre, aire).

from abc import ABC, abstractmethod
from math import pi 

class Forme(ABC) :
    def __init__(self, forme):
        self.forme = forme
        

    @abstractmethod
    def calcul_aire(self) :
        pass

    @abstractmethod
    def calcul_perimetre(self) :
        pass

class Rectangle(Forme) :
    def __init__(self, forme, longueur, largeur):
        super().__init__(forme)
        self.longueur = longueur
        self.largeur = largeur
    
    def calcul_aire(self) :
        aireR = self.longueur * self.largeur
        print(f"L'aire du rectangle est égale à {aireR}")
    
    def calcul_perimetre(self):
        perimetreR = (self.largeur + self.longueur)*2
        print(f"Le périmètre du rectangle est égal à {perimetreR}")

class Cercle(Forme) :
    def __init__(self, forme, rayon):
        super().__init__(forme)
        self.rayon = rayon

    def calcul_aire(self) :
        aireC = pi * self.rayon * self.rayon
        print(f"L'aire du cercle est égale à {round(aireC,2)}")
    
    def calcul_perimetre(self):
        perimetreC = 2*pi*self.rayon
        print(f"Le périmètre du cercle est égal à {round(perimetreC,2)}")

rectangle = Rectangle("rectangle", 5, 10)
cercle = Cercle("cercle", 15)
rectangle.calcul_aire() #L'aire du rectangle est égale à 50
rectangle.calcul_perimetre() #Le périmètre du rectangle est égal à 30
cercle.calcul_aire() #L'aire du cercle est égale à 706.86
cercle.calcul_perimetre() #Le périmètre du cercle est égal à 94.25

