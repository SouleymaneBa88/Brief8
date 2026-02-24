from livre import Livre
from magazine import Magazine
from adherent import Adherent
# =====================================|
# GESTIONNAIRE du bibliotheque         |
# =====================================|
class GestionnaireBibliotheque:

    def __init__(self):
        self.documents = []
        self.adherents = []

    def ajouter_document(self):
        """ permet d'ajoute livre/magazine """
        print("1. Livre")
        print("2. Magazine")
        choix = int(input("Choix: "))

        titre = input("Titre: ")
        auteur = input("Auteur: ")
        categorie = input("Categorie: ")

        match choix:
            case 1:
                doc = Livre(titre, auteur, categorie)
            case 2:
                doc = Magazine(titre, auteur, categorie)
            case _:
                print("Choix invalide.")
                return

        self.documents.append(doc)
        print("Document ajouté.")

    def ajouter_adherent(self, nom):
        """ Ajoute un adherent """
        self.adherents.append(Adherent(nom))
        print("Adherent ajouté.")

    def rechercher_document(self, titre):
        """ recherche avec le titre du livre ou magazine """
        for doc in self.documents:
            if doc.titre.lower() == titre.lower():
                return doc
        return None

    def rechercher_adherent(self, nom):
        """ recherche avec le nom de l'adherent """

        for ad in self.adherents:
            if ad.nom.lower() == nom.lower():
                return ad
        return None

    def afficher_documents(self):
        """ afficher la liste des documents """
        if not self.documents:
            print("Aucun document.")
            return

        for doc in self.documents:
            print(doc.Catalogue())

    def afficher_adherents(self):

        if not self.adherents:
            print("Aucun adherent.")
            return

        for ad in self.adherents:
            print(ad)