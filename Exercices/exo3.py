# 1. Créer un classe WaterTank qui possédera les attributs d'instance suivants :
# 1. Poids de la citerne à vide: float
# 2. Capacité maximale: float
# 3. Niveau de remplissage:float

class WaterTank():
    poids_total = 0
    niveau_total = 0

    def __init__(self, poids = float, capacite = float, niveau = float):
        self.poids = poids
        self.capacite = capacite
        if niveau > capacite : 
            niveau = capacite
        self.niveau = niveau
        WaterTank.poids_total += self.poids + self.niveau
        WaterTank.niveau_total += self.niveau 

    @staticmethod
    def affichage(citernes) :
        for citerne in citernes :
            print(f"Poids : {citerne.poids}, Capacité : {citerne.capacite}, Niveau : {citerne.niveau}")
        
# 2. Créer les méthodes suivantes propre à chaque instance de classe:
# 1. Méthode indiquant le poids total
# 2. Méthode pour remplir la citerne avec un nombre de litre d'eau
# 3. Méthode pour vider la citerne d'eau d'un nombre de litre d'eau
    @classmethod
    def afficher_poids_total(cls) :
        print(f"Le poids total est de {WaterTank.poids_total} kg")

    def remplissage(self, litres) :
        disponibilité = self.capacite - self.niveau
        if disponibilité > litres :
            niveau = self.niveau + litres
            print(f"Le niveau de la citerne est désormais de {niveau} litres")
        else : 
            niveauTrop = self.niveau + litres
            surplu = self.capacite - niveauTrop
            print(f"La capacité a été atteinte, un surplu d'eau de {surplu} a été perdu !")

    def vidage(self, litres) :
        vidage = self.niveau - litres
        if vidage > self.niveau :
            print("Il n'y a pas assez d'eau dans la citerne")
        else :
            print(f"La citerne a {litres} litres en moins")
# 3. Créer un atribut de classe qui contiendra la totalité des volumes d'eau des citernes.
    @classmethod
    def total_volume(cls) :
         print(f"Le niveau total est de {WaterTank.niveau_total} litres")

citernes = [WaterTank(1500, 30, 10), WaterTank(2000, 500, 250), WaterTank(1200, 90, 0)]
WaterTank.affichage(citernes)
WaterTank.afficher_poids_total()
citernes[0].remplissage(25)
citernes[0].vidage(10)
WaterTank.total_volume()