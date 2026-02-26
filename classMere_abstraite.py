from abc import ABC, abstractmethod


# =====================================|
# CLASSE ABSTRAITE DOCUMENT            |
# =====================================|
class Document(ABC):

    def __init__(self, titre, auteur, categorie):
        self.titre = titre
        self.auteur = auteur
        self.categorie = categorie
        self.__disponiblite = True

    @abstractmethod
    def Catalogue(self):
        pass

    @abstractmethod
    def Emprunt(self):
        pass

    @abstractmethod
    def Retourne(self):
        pass

    @property
    def disponiblite(self):
        return self._disponiblite
    
    @disponiblite.setter
    def disponiblite(self, valeur):
        if isinstance(valeur, bool):
            self._disponiblite = valeur
        else:
            print("Valeur invalide")