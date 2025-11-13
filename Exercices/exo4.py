class Rectangle():
    def __init__(self, longueur, largeur):
        self.longueur = longueur
        self.largeur = largeur
    
    def perimetre(self):
        peri = (self.longueur*2) + (self.largeur*2)
        print(f"Le périmètre du rectangle est de {peri} cm")
    
    def surface(self) :
        surf = (self.longueur * self.largeur)
        print(f"La surface du rectangle est de {surf} cm au carré")

class Pave(Rectangle):
    def __init__(self, longueur, largeur, hauteur):
        super().__init__(longueur, largeur)
        self.hauteur = hauteur
    
    def volume(self):
        print(f"Le volume est de : {super().surface() * self.hauteur}cm au cube")
    
    def perimetre(self):
        periP = (self.largeur+self.hauteur+self.longueur)*4
        print(f"Le périmètre du pavé est de {periP} cm") 
    
    def surface(self):
        surfP = (super().surface() *2) + (self.largeur*self.hauteur*2)+(self.longueur*self.hauteur*2)
        print(f"La surface du pavé est de {surfP} cm")

