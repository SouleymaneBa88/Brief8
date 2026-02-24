
# =====================================|
# ADHERENT                             |
# =====================================|
class Adherent:

    def __init__(self, nom):
        self.nom = nom
        self.liste_emprunts = []

    def emprunter(self, document):
        """ permet a l'dherent d'emprunter un livre ou une magazine """
        if not document.disponiblite:
            print("Impossible : document indisponible.")
            return

        document.Emprunt()
        self.liste_emprunts.append(document)
        print(f"{self.nom} a emprunté {document.titre}.")

    def retourner(self, document):
        """ retouner un livre ou une magazine emprunter """
        if document.disponiblite:
            print("Impossible : document déjà disponible.")
            return

        if document not in self.liste_emprunts:
            print("Ce document ne vous appartient pas.")
            return

        document.Retourne()
        self.liste_emprunts.remove(document)
        print(f"{self.nom} a retourné {document.titre}.")

    def afficher_emprunts(self):
        """ affihe la liste des empruntes """
        if not self.liste_emprunts:
            print("Aucun emprunt.")
        else:
            for doc in self.liste_emprunts:
                print(doc.Catalogue())

    def __str__(self):
        return f"Adherent | {self.nom}"