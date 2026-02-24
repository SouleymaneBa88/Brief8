from classMere_abstraite import Document
# =====================================|
# MAGAZINE                             |
# =====================================|
class Magazine(Document):

    def Catalogue(self):
        return f"Magazine | {self.titre} | {self.auteur} | {self.categorie} | Disponible: {self.disponiblite}"

    def Emprunt(self):
        if self.disponiblite:
            self.disponiblite = False
            print("Emprunt du magazine réussi.")
        else:
            print("Magazine déjà emprunté.")

    def Retourne(self):
        if not self.isponiblite:
            self.disponiblite = True
            print("Magazine retourné avec succès.")
        else:
            print("Magazine déjà disponible.")