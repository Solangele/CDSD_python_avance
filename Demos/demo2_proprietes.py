class Chien() :

    def __init__(self, nom, age, race):
        self.nom = nom #attribut public
        self._age = age #attribut protégé (protected)
        self.__race = race #attribut privé (private)
    
    def aboyer(self, texte) :
        print(f"{self.nom} aboie sur {texte}")
    
    #Le décorateur @property permet de définir le getter pour accéder à l'attribut age(lecture seule)
    @property
    def age(self):
        return ("age" + self._age)
    
    #Le décorateur @nom_property.setter permet de modifier l'attribut correspondant (écriture seule)
    #Il n'est pas obligatoire si on souhaite que l'attribut soit non-modifiable
    @age.setter
    def age(self, value):
        self._age = value    
    
    def get_race(self) :
        return self.__race


chien = Chien("Rex","5", "Berger Allemand")
print(chien.nom)
print(chien.age)
print(chien.get_race())