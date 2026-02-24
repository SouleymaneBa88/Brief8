from classMere_abstraite import Document
# =====================================|
# LIVRE                                |
# =====================================|
class Livre(Document):

    def Catalogue(self):
        return f"Livre | {self.titre} | {self.auteur} | {self.categorie} | Disponible: {self.disponiblite}"
    
  
    def Emprunt(self):
        if self.disponiblite:
            self.disponiblite = False
            print("Emprunt du livre réussi.")
        else:
            print("Livre déjà emprunté.")

    def Retourne(self):
        if not self.disponiblite:
            self.disponiblite = True
            print("Livre retourné avec succès.")
        else:
            print("Livre déjà disponible.")