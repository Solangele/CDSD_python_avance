# Vehicule (interfaces)
# Exercice :

# Créez une classe abstraite Vehicule représentant un véhicule. Elle aura deux propriétés :

# nom qui stocke le nom du véhicule.
# marque qui stocke la marque du véhicule.
# La classe Vehicule possédera également une méthode __str__() qui retourne une description du véhicule.

# Ensuite, vous créerez plusieurs classe abstraite représentant des comportements spécifiques des véhicules :

# Motorise : un véhicule qui peut démarrer().
# Electrique : un véhicule qui peut se recharger().
# Volant : un véhicule qui peut décoller() et atterrir().
# Flottant : un véhicule qui peut naviguer() sur l'eau.
# Vous devez implémenter ces classes abstraites dans différentes classes (qui hériterons toutes de la classe Vehicule) et déclarer les méthodes correspondante. Voici les classes à créer :

# Voiture : un véhicule qui implémente l'interface Motorise.
# VoitureHybride : un véhicule qui implémente les interfaces Motorise et Electrique.
# Hydravion : un véhicule qui implémente les interfaces Motorise, Volant, et Flottant.
# Enfin, créez des objets de chaque type de véhicule (Voiture, VoitureHybride, Hydravion) en leur donnant des noms et des marques, puis affichez les informations de chaque véhicule et effectuez les actions correspondantes (démarrer, recharger, décoller, etc.).

from abc import ABC, abstractmethod


class Vehicule() :
    def __init__(self, nom, marque):
        self.nom = nom
        self.marque = marque
    
    def __str__(self):
        return (f"Véhicule de nom : {self.nom} et de marque : {self.marque}")
    
class Motorise(ABC) :
    @abstractmethod
    def demarrer(self) :
        pass

class Electrique(ABC) :
    @abstractmethod
    def recharger(self) :
        pass

class Volant (ABC) :
    @abstractmethod
    def decoller(self) :
        pass

    @abstractmethod
    def atterir(self) :
        pass

class Flottant (ABC) :
    @abstractmethod
    def navigation(self) :
        pass

class Voiture (Vehicule, Motorise) :
    def demarrer(self) :
        print("Vroom")

class VoitureHybride(Vehicule, Motorise, Electrique) :
    def demarrer(self) :
        print("Vroom Grzz")

    def recharger(self) :
        print("Grzzzzz")
    
class Hydravion(Vehicule, Motorise, Volant, Flottant) :
    def demarrer(self) :
        print("Bip bip bip")

    def decoller(self) :
        print("Décollage en cours !!")

    def atterir(self) :
        print("Atterissage en cours !!")

    def navigation(self) :
        print("Bloup bloup bloup")


voiture = Voiture("208", "Peugeot")
voitureHybride = VoitureHybride("3008", "Peugeot")
hydravion = Hydravion("Hydr", "Avion")
voiture.demarrer() #Vroom
voitureHybride.demarrer() #Vroom Grzz
voitureHybride.recharger() #Grzzzzz
hydravion.demarrer() #Bip bip bip
hydravion.decoller() #Décollage en cours !!
hydravion.atterir() #Atterissage en cours !!
hydravion.navigation() #Bloup bloup bloup
print(voiture) #Véhicule de nom : 208 et de marque : Peugeot
print(voitureHybride)#Véhicule de nom : 3008 et de marque : Peugeot