from GestionnaireBiblio import GestionnaireBibliotheque
# =====================================|
# MENU principal                       |
# =====================================|
class Menu:

    def __init__(self):
        self.gestion = GestionnaireBibliotheque()

    def lancer(self):

        while True:

            print("\n===== BIBLIOTHEQUE =====")
            print("1. Ajouter document")
            print("2. Ajouter adherent")
            print("3. Lister documents")
            print("4. Lister adherents")
            print("5. Emprunter")
            print("6. Retourner")
            print("7. Voir emprunts")
            print("8. Quitter")

            choix = int(input("Menu: "))

            match choix:

                case 1:
                    self.gestion.ajouter_document()

                case 2:
                    nom = input("Nom: ")
                    self.gestion.ajouter_adherent(nom)

                case 3:
                    self.gestion.afficher_documents()

                case 4:
                    self.gestion.afficher_adherents()

                case 5:
                    nom = input("Nom adherent: ")
                    titre = input("Titre document: ")

                    ad = self.gestion.rechercher_adherent(nom)
                    doc = self.gestion.rechercher_document(titre)

                    if ad and doc:
                        ad.emprunter(doc)
                    else:
                        print("Introuvable.")

                case 6:
                    nom = input("Nom adherent: ")
                    titre = input("Titre document: ")

                    ad = self.gestion.rechercher_adherent(nom)
                    doc = self.gestion.rechercher_document(titre)

                    if ad and doc:
                        ad.retourner(doc)
                    else:
                        print("Introuvable.")

                case 7:
                    nom = input("Nom adherent: ")
                    ad = self.gestion.rechercher_adherent(nom)

                    if ad:
                        ad.afficher_emprunts()
                    else:
                        print("Introuvable.")

                case 8:
                    print("Fin du programme.")
                    break

                case _:
                    print("Choix invalide.")


menu = Menu()
menu.lancer()