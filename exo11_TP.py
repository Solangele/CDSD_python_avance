# TP Python : Gestion d’une bibliothèque
# Objectif : Créer une application console en Python qui simule la gestion d'une bibliothèque en utilisant toutes les notions avancé : heritage, abstraction, enum, gestions des exceptions.

# Taches :
# Créer une classe abstraite Document qui représentera l’élément de base de votre bibliothèque. Elle contiendra :

# un attribut de classe nb_document (int)
# la propriété titre (String)
# la propriété anneePublication (Int)
# une méthode abstraite afficherInfos() qui sera redéfinie pour afficher les détails spécifique
# une méthode de classe afficherNbDocument() qui affichera le nombre de document instancié
# Créer une classe enum Genre qui permettra de classifier les livres par catégorie.

# Ex: ROMAN, SCIENCE_FICTION, FANTASTIQUE
# À partir de Document, créer deux classes :

# Une classe Livre qui contiendra :
# une propriété auteur: String,
# une propriété nbPages: Int
# une propriété genre: Genre (enum)
# un constructeur secondaire (methode static) qui ne prend que le titre, l'auteur et le genre (nbPages sera à 100 et anneePublication à 0 par défaut)
# une méthode static compteurPages() qui prend une liste de Livre et retourne le total de pages.
# Une classe Magazine qui contiendra :
# une propriété numero: Int
# Créer une classe abstraite Empruntable que sera hérité par Livre uniquement contenant :

# une propriété estEmprunte: Boolean,
# une méthode abstraite emprunter()
# une méthode abstraite rendre()
# Créer une classe abstraite Consultable qui sera implémenté par Livre et Magazine contenant :

# une méthode abstraite consulter() qui affiche : "Vous consultez ce document."
# Créer 2 exceptions personnalisé : DocumentDejaEmprunteException et DocumentNonEmprunteException

# Implémenter les méthodes emprunter() et rendre() dans Livre afin quelle consulte le booléen estEmprunte :

# Si nous pouvons l'emprunter ou le rendre alors afficher un texte de succès.
# Sinon renvoyé l'exception correspondante.
# Dans la fonction principale :

# Créez plusieurs livres (de genres différents) et magazines.

# Stockez-les dans une liste.

# Affichez la liste complète des documents avec afficherInfos().

# Simulez plusieurs actions :

# consultation d’un livre ou d’un magazine
# emprunt d’un livre
# tentative d’emprunt d’un livre déjà emprunté
# tentative de rendre un livre non emprunté
# retour d’un livre emprunté
# Bonus :
# Chacune des classes doivent être dans des scripts à part, puis importer dans le script principal.

# Créer un IHM permettant à l'utilisateur d'effectuer toutes les actions précédentes jusqu'à ce qu'il quitte le programme :

# ====== GESTION BIBLIOTHEQUE ======
# 1. Consulter
# 2. Emprunt
# 3. Restitution
# 0. Quitter
# Nous pourrons également ajouter une option Ajouter Document et Retirer Document
# Exemple :

# --- Liste des documents ---
# Livre: "The Witcher", Andrzej Sapkowski, 1993, 320 pages, Genre: FANTASTIQUE
# Magazine: "Canard PC", n°420, 2023
# Livre: "Harry Potter", J.K. Rowling, 0000, 100 pages, Genre: ROMAN

# Consultation du magazine "Canard PC"...
# Vous consultez ce document.

# Tentative d’emprunt du livre "The Witcher"...
# Emprunt réussi !

# Tentative d’emprunt du livre "The Witcher" à nouveau...
# ERREUR : Ce livre est déjà emprunté !

# Tentative de rendre le livre "Harry Potter" sans l’avoir emprunté...
# ERREUR : Ce document n’a pas été emprunté !

# Retour du livre "The Witcher"...
# Le livre est maintenant disponible.

from abc import ABC, abstractmethod
from enum import Enum, auto


class Document(ABC) :
    nb_document = 0

    def __init__(self, titre : str, anneePublication : int):
        self.titre = titre
        self.anneePublication = anneePublication

    @abstractmethod
    def afficherInfos(self) :
        pass

    @classmethod
    def afficherNbDocument(cls):
        print(f"Nous possédons {cls.nb_document} document(s).")


class Genre(Enum):
    ROMAN = 1
    JEUNESSE = 2
    POLARD = 3
    SCIENCE_FICTION = 4
    FANTASTIQUE = 5


class Empruntable(ABC) :
    def __init__(self, estEmprunte : bool):
        self.estEmprunte = estEmprunte

    @abstractmethod
    def emprunter(self) :
        pass

    @abstractmethod
    def rendre(self) :
        pass

class Consultable(ABC) :

    @abstractmethod
    def consulter(self) :
        print("Vous consultez ce document")

class DocumentDejaEmprunteException(Exception):
    def __init__(self, message):
        self.message = message

class DocumentNonEmprunteException(Exception):
    def __init__(self, message):
        self.message = message

class Livre(Document, Consultable, Empruntable) :
    def __init__(self, titre, genre, auteur : str, anneePublication, nbPages : int):
        super().__init__(titre, anneePublication)
        Empruntable.__init__(self, estEmprunte = False)
        self.auteur = auteur
        self.nbPages = nbPages
        self.genre = genre

    @staticmethod
    def constructeur_secondaire(self,titre : str, auteur : str, genre : Genre):
        livre = Livre(titre, genre, auteur, 0, 100)
        return livre
    
    @staticmethod
    def compteurPages(liste_livre : list) :
        nb_page_total = 0
        for livre in liste_livre :
            nb_page_total += livre.nbPages
        return nb_page_total
    
    def afficherInfos(self):
        print("Des livres sont disponibles")

    def emprunter(self) :
        try :
            if self.estEmprunte : 
                raise DocumentDejaEmprunteException ("Le livre n'est pas empruntable")
        except DocumentDejaEmprunteException as e:
            print(e)
        else :
            print("Vous pouvez emprunter le livre")
            self.estEmprunte = True

    def rendre(self) :
        try :
            if not self.estEmprunte : 
                raise DocumentNonEmprunteException ("Erreur, le livre n'a pas été emprunté")
        except DocumentNonEmprunteException as e :
            print(e)
        else :
            print("Vous avez rendu le livre")
            self.estEmprunte = False

    def consulter(self) :
        print("Vous consultez ce document")

class Magazine(Document, Consultable) : 
    def __init__(self, titre, anneePublication, numero : int):
        super().__init__(titre, anneePublication)
        self.numero = numero

    def afficherInfos(self):
        print("Des magazines sont disponibles")

    def consulter(self) :
        print("Vous consultez ce document")

liste_livre = [Livre("The Witcher","FANTASTIQUE", "Andrzej Sapkowski", 1993, 320),
               Livre.constructeur_secondaire("Harry Potter", "ROMAN", "J.K. Rowling"),
               Magazine("Canard PC",2023, 420)]


# ======= Correction =======
# from abc import ABC, abstractmethod
# from enum import Enum, auto

# class Document(ABC):
#     nb_document = 0

#     def __init__(self, titre: str, annee_publication: int):
#         self.titre = titre 
#         self.annee_publication = annee_publication

#     @abstractmethod
#     def afficher_infos(self):
#         pass

#     @classmethod
#     def afficher_nb_document(cls):
#         print(f"Nous avonc actuellement {cls.nb_document} documents dans notre bibliotheque.")

# class Genre(Enum):
#     ROMAN = auto()
#     SCIENCE_FICTION = auto()
#     FANTASTIQUE = auto()

# class Empruntable(ABC):
#     def __init__(self):
#         self.est_emprunte = False

#     @abstractmethod
#     def emprunter(self):
#         pass

#     @abstractmethod
#     def rendre(self):
#         pass

# class Consultable(ABC):
#     @abstractmethod
#     def consulter(self):
#         print("Vous consultez ce document.")

# class DocumentDejaEmprunteException(Exception):
#     pass

# class DocumentNonEmprunteException(Exception):
#     pass


# class Livre(Document, Empruntable, Consultable):
#     def __init__(self, titre: str, annee_publication: int, auteur: str, nb_pages: int, genre: Genre):
#         super().__init__(titre, annee_publication)
#         Empruntable.__init__(self)
#         self.auteur = auteur
#         self.nb_pages = nb_pages
#         self.genre = genre

#     @staticmethod
#     def constructeur_secondaire(self, titre: str, auteur: str, genre: Genre):
#         return Livre(titre, 0, auteur, 100, genre)
    
#     @staticmethod
#     def compterPages(liste_livre: list):
#         total = 0
#         for livre in liste_livre:
#             total += livre.nb_pages
        
#         return total
    
#     def afficher_infos(self):
#         print(f"Livre ({self.titre, self.auteur, self.annee_publication, self.nb_pages, self.genre.name})")

#     def emprunter(self):
#         if self.est_emprunte == True: 
#             raise DocumentDejaEmprunteException("Vous ne pouvez pas emprunter un livre déjà emprunté...")
#         else:
#             print("Emprunt réussi !")
#             self.est_emprunte = True

#     def rendre(self):
#         if self.est_emprunte == False: 
#             raise DocumentNonEmprunteException("Vous ne pouvez pas rendre un livre qui n'a pas été emprunté...")
#         else:
#             print("Le livre est maintenant disponible.")
#             self.est_emprunte = False
        
#     def consulter(self):
#         super().consulter()
    
# class Magazine(Document, Consultable):
#     def __init__(self, titre, annee_publication, numero):
#         super().__init__(titre, annee_publication)
#         self.numero = numero

#     def afficher_infos(self):
#         print(f"Magazine ({self.titre, self.annee_publication, self.numero})")

#     def consulter(self):
#         super().consulter()

# def menu():
#     return """
#     ====== GESTION BIBLIOTHEQUE ======
#     1. Consulter
#     2. Emprunt
#     3. Restitution
#     0. Quitter
#     """

# def display_liste(liste_livre):
#     cpt = 1
#     for livre in list_livre:
#         print(cpt,". ", end="")
#         livre.afficher_infos()
#         cpt += 1

# def choisir_document(liste_livre) -> int: 
#     display_liste(liste_livre)
#     user_livre_choice = int(input("Veuillez choisir le livre : "))

#     return user_livre_choice

# list_livre = [
#     Livre("The witcher", 2000, "Andrej", 600, Genre.FANTASTIQUE),
#     Livre("les 12 travaux", 1990, "Socrate", 500, Genre.ROMAN),
#     Magazine("Canard PC", 2000, 3),
#     ]


# while True:
#     print(menu())
#     user_choice = int(input("Veuillez faire un choix : "))

#     match user_choice:
#         case 1 :
#             livre_id = choisir_document(list_livre)
#             list_livre[livre_id-1].consulter()
#         case 2 :
#             livre_id = choisir_document(list_livre)
#             try:
#                 list_livre[livre_id-1].emprunter()
#             except DocumentDejaEmprunteException as e:
#                 print(e)
#         case 3: 
#             livre_id = choisir_document(list_livre)
#             try:
#                 list_livre[livre_id-1].rendre()
#             except DocumentNonEmprunteException as e:
#                 print(e)
#         case 0:
#             break
#         case _:
#             print("Erreur, choix indisponible")


