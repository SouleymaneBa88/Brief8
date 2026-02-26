from classMere_abstraite import Document

class Livre(Document):

    def __init__(self, id_doc, titre, auteur, categorie, disponibilite=True):
        super().__init__(titre, auteur, categorie)
        self.id_doc = id_doc
        self._disponibilite = disponibilite

    def Catalogue(self):
        return f"Livre | {self.titre} | {self.auteur} | {self.categorie} | Disponible: {self.disponibilite}"

    def Emprunt(self):
        if self.disponibilite:
            self.disponibilite = False
        else:
            print("Livre déjà emprunté.")

    def Retourne(self):
        if not self.disponibilite:
            self.disponibilite = True
        else:
            print("Livre déjà disponible.")