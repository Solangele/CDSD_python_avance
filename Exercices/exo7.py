# Exercice 7 - Duck typing - Electroménager
# Objectifs
# Utiliser des méthodes qui sont communs entre plusieurs classes sans parentées.

# Taches
# Créer les classes suivantes :

# Mixeur : possède la méthode allumer(), mixer(), broyer()
# Broyeur : possède la méthode allumer(), broyer()
# Cookeo : possède la méthode allumer(), mixer(), cuire(), rechauffer()
# Four : possède la méthode allumer(), cuire(), rechauffer()
# La classe Cookeo héritera de la classe Mixeur.

# Créer une liste possédant au moins un objet de chaucune des classes du (1)

# Dans une boucle:

# utilisez la méthode allumer() de chacun des éléments.
# utilisez la méthode cuire() et mixer() des classes ayant cette méthodes.


class Mixeur():
    def allumer(self):
        print("Le mixeur s'allume !")

    def mixer(self) :
        print("Le mixeur mixe !")

    def broyer() :
        print("Le mixeur broie !")

class Broyeur() :
    def allumer(self):
        print("Le broyeur s'allume !")

    def broyer() :
        print("Le broyeur broie !")

class Cookeo(Mixeur) :
    def allumer(self):
        print("Le cookeo s'allume !")

    def mixer(self) :
        print("Le cookeo mixe !")

    def cuire(self):
        print("Le cookeo cuit !")

    def rechauffer(self) :
        print("Le cookeo réchauffe !")

class Four() :
    def allumer(self):
        print("Le four s'allume !")

    def cuire(self):
        print("Le four s'allume !")

    def rechauffer(self) :
        print("Le four réchauffe !")

list_element = [Mixeur(), Broyeur(), Cookeo(), Four()]

for element in list_element:
    element.allumer()

    if "cuire" in dir(element.__class__):
        element.cuire()
    
    if "mixer" in dir(element.__class__):
        element.mixer()
# Le mixeur s'allume !
# Le mixeur mixe !
# Le broyeur s'allume !
# Le cookeo s'allume !
# Le cookeo cuit !
# Le cookeo mixe !
# Le four s'allume !
# Le four s'allume !