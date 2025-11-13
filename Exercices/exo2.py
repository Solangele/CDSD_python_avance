import math

# Créer un classe CompteBancaire qui représente un compte bancaire, ayant pour
# attributs :
# 1. numeroCompte:int
# 2. nom:str
# 3. solde:int
class Compte_Bancaire():

# 2. Créer un constructeur ayant comme paramètres: numero_compte, nom, solde.
    def __init__(self, numeroCompte : int, nom : str, solde : int):
        self.numeroCompte = numeroCompte
        self.nom = nom
        self.solde = solde

# 3. Créer une méthode Versement() qui gère les versements
    def set_Versement(self,montant : int):
        solde_total = self.solde + montant
        print(f" Avec le versement de {montant}€, votre compte est de : {solde_total}€")

# 4. Créer une méthode Retrait() qui gère les retraits
    def set_retrait(self, retrait:int) :
        if self.solde > retrait : 
            solde_total2 = self.solde - retrait
            print(f" Avec le retrait de {retrait}€, votre compte est de : {solde_total2}€")
        else : 
            print("Votre solde est insuffisant pour effectuer ce retrait !")

# 5. Créer une méthode Agios() permettant d'appliquer les agios à un pourcentage de 5% du solde
    def set_agios(self) :
        agios = 0.05
        if self.solde < 0 :
            self.solde = self.solde - (math.fabs(self.solde) * agios)
            print(self.solde)
        else : 
            print("Il n'y a pas d'agios, le compte n'est pas à découvert !")

# 6. Créer une méthode afficher() permettant d'afficher les détails sur le compte.
    def affichage(self):
        print(f"Numéro de compte : {self.numeroCompte}, Nom du client : {self.nom}, Solde du compte : {self.solde}")

compte1 = Compte_Bancaire(12345, "Durand", 25000)
compte2 = Compte_Bancaire(12356, "Dupond", -500)
compte1.affichage
compte2.set_agios()
compte1.set_retrait(26000)
