from GestionnaireBiblio import GestionnaireBibliotheque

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

            try:
                choix = int(input("Menu: "))
            except ValueError:
                print("Veuillez entrer un nombre.")
                continue

            # =========================
            # MATCH CASE
            # =========================
            match choix:

                case 1:
                    self.gestion.ajouter_document()

                case 2:
                    self.gestion.ajouter_adherent()

                case 3:
                    self.gestion.afficher_documents()

                case 4:
                    self.gestion.afficher_adherents()

                # =========================
                # EMPRUNT
                # =========================
                case 5:

                    self.gestion.afficher_adherents()
                    id_adherent = input(" Choisir ID Adhérent: ")

                    print("\n1. Livre")
                    print("2. Magazine")
                    choix_type = input("Choix: ")

                    if choix_type == "1":
                        self.gestion.afficher_livres()

                    elif choix_type == "2":
                        self.gestion.afficher_magazines()

                    else:
                        print("Choix invalide.")
                        continue

                    id_doc = input(" Choisir ID Document: ")
                    self.gestion.emprunter_document(id_adherent, id_doc)

                # =========================
                # RETOUR
                # =========================
                case 6:

                    print("\n===== RETOUR DOCUMENT =====")
                    print("1. Livre")
                    print("2. Magazine")

                    choix_type = input("Choix: ")

                    if choix_type == "1":
                        self.gestion.afficher_livres()

                    elif choix_type == "2":
                        self.gestion.afficher_magazines()

                    else:
                        print("Choix invalide.")
                        continue

                    id_doc = input(" Choisir ID Document à retourner: ")
                    self.gestion.retourner_document(id_doc)

                case 7:
                    self.gestion.afficher_emprunts()

                case 8:
                    print("Fin du programme.")
                    break

                case _:
                    print("Choix invalide.")

menu = Menu()
menu.lancer()