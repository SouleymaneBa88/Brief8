from classMere_abstraite import Document

class Magazine(Document):

    def Catalogue(self):
        return f"Magazine | {self.titre} | {self.auteur} | {self.categorie} | Disponible: {self.disponiblite}"

    def Emprunt(self):
        if self.disponiblite:
            self.disponiblite = False
        else:
            print("Magazine déjà emprunté.")

    def Retourne(self):
        if not self.disponiblite:
            self.disponiblite = True
        else:
            print("Magazine déjà disponible.")