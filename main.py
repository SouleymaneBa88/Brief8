from GestionnaireBiblio import GestionnaireBibliotheque
from authentification import authentification

class Menu:

    def __init__(self):
        self.gestion = GestionnaireBibliotheque()
        self.authentif = authentification()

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
            print("8. Deconnection")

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
                    break
                case _:
                    print("Choix invalide.")


    def compte(self):
        while True:
            print("Si vous n'avez pas  de compte inscrivez-vous (choix=1)")
            print("1.Inscrivez-vous")
            print("2.Connectez-vous")
            choix = int(input("Menu "))
            if choix == 1:
                self.authentif.inscription()
                print("Inscription avec Succes!")
            elif choix == 2:
                self.authentif.connexion()
                if not self.authentif.connexion():
                    print("oups")
                else:
                    menu = Menu()
                    menu.lancer()
                break
            else:
                print("Choix incorrect, Choisi entre 1 et 2")

programme = Menu()
programme.compte()