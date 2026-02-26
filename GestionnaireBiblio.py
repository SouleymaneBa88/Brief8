from base_data import DataBase

class GestionnaireBibliotheque:

    def __init__(self):
        self.db = DataBase()
        self.connection = self.db.get_connection()

    # =========================
    # AJOUT DOCUMENT
    # =========================
    def ajouter_document(self):
        cursor = self.connection.cursor()

        print("1. Livre")
        print("2. Magazine")
        choix = input("Choix: ")

        titre = input("Titre: ")
        auteur = input("Auteur: ")
        categorie = input("Categorie: ")

        if choix == "1":
            type_doc = "Livre"
        elif choix == "2":
            type_doc = "Magazine"
            auteur = None
        else:
            print("Choix invalide.")
            return

        cursor.execute("""
            INSERT INTO Document(titre, auteur, categorie, type_doc, disponiblite)
            VALUES (%s, %s, %s, %s, TRUE)
        """, (titre, auteur, categorie, type_doc))

        self.connection.commit()
        cursor.close()
        print("Document ajouté ")

    # =========================
    # AJOUT ADHERENT
    # =========================
    def ajouter_adherent(self):
        cursor = self.connection.cursor()
        nom = input("Nom: ")

        cursor.execute("""
            INSERT INTO Adherent(nom)
            VALUES (%s)
        """, (nom,))

        self.connection.commit()
        cursor.close()
        print("Adhérent ajouté ")

    # =========================
    # AFFICHER ADHERENTS
    # =========================
    def afficher_adherents(self):
        cursor = self.connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM Adherent")
        resultats = cursor.fetchall()

        print("\n LISTE DES ADHÉRENTS")
        print("-" * 40)

        for row in resultats:
            print(f"ID: {row['id_adherent']}")
            print(f"Nom: {row['nom']}")
            print("-" * 40)


        cursor.close()

    # =========================
    # AFFICHER LIVRES
    # =========================
    def afficher_livres(self):
        cursor = self.connection.cursor(dictionary=True)

        cursor.execute("""
            SELECT * FROM Document
            WHERE type_doc = 'Livre'
        """)

        resultats = cursor.fetchall()

        print("\n LISTE DES LIVRES")
        print("-" * 40)

        for row in resultats:
            print(f"ID: {row['id_doc']}")
            print(f"Titre: {row['titre']}")
            print(f"Disponible: {row['disponiblite']}")
            print("-" * 50)

        cursor.close()

    # =========================
    # AFFICHER MAGAZINES
    # =========================
    def afficher_magazines(self):
        cursor = self.connection.cursor(dictionary=True)

        cursor.execute("""
            SELECT * FROM Document
            WHERE type_doc = 'Magazine'
        """)

        resultats = cursor.fetchall()

        print("\n LISTE DES MAGAZINES")
        print("-" * 40)

        for row in resultats:
            print(f"ID: {row['id_doc']}")
            print(f"Titre: {row['titre']}")
            print(f"Disponible: {row['disponiblite']}")
            print("-" * 50)

        cursor.close()

    # =========================
    # EMPRUNT
    # =========================
    def emprunter_document(self, id_adherent, id_doc):

        cursor = self.connection.cursor()

        cursor.execute("""
            SELECT disponiblite FROM Document
            WHERE id_doc = %s
        """, (id_doc,))

        result = cursor.fetchone()

        if not result:
            print("Document introuvable.")
            return

        if not result[0]:
            print("Document déjà emprunté ")
            return

        cursor.execute("""
            INSERT INTO Emprunts(date_emp, id_doc, id_adherent)
            VALUES (NOW(), %s, %s)
        """, (id_doc, id_adherent))

        cursor.execute("""
            UPDATE Document
            SET disponiblite = FALSE
            WHERE id_doc = %s
        """, (id_doc,))

        self.connection.commit()
        cursor.close()

        print("Emprunt effectué ")

    # =========================
    # RETOUR 
    # =========================
    def retourner_document(self, id_doc):

        cursor = self.connection.cursor()

        # Vérifier si le document existe et est emprunté
        cursor.execute("""
            SELECT e.id_emp
            FROM Emprunts e
            WHERE e.id_doc = %s
            AND e.date_retour IS NULL
        """, (id_doc,))

        emprunt = cursor.fetchone()

        if not emprunt:
            print(" Ce document n'est pas actuellement emprunté.")
            return

        id_emp = emprunt[0]

        # Mettre à jour date_retour
        cursor.execute("""
            UPDATE Emprunts
            SET date_retour = NOW()
            WHERE id_emp = %s
        """, (id_emp,))

        # Remettre le document disponible
        cursor.execute("""
            UPDATE Document
            SET disponiblite = TRUE
            WHERE id_doc = %s
        """, (id_doc,))

        self.connection.commit()
        cursor.close()

        print(" Retour effectué avec succès.")
    # =========================
    # AFFICHER EMPRUNTS
    # =========================
    def afficher_emprunts(self):
        cursor = self.connection.cursor(dictionary=True)

        cursor.execute("""
            SELECT e.id_emp, d.titre, a.nom, e.date_emp, e.date_retour
            FROM Emprunts e
            JOIN Document d ON e.id_doc = d.id_doc
            JOIN Adherent a ON e.id_adherent = a.id_adherent
            ORDER BY e.date_emp DESC
        """)

        resultats = cursor.fetchall()

        print("\n LISTE DES EMPRUNTS")
        print("-" * 60)

        for row in resultats:
            retour = row['date_retour'] if row['date_retour'] else "En cours"
            print(f"ID: {row['id_emp']}")
            print(f"TITRE: {row['titre']}")
            print(f"NOM: {row['nom']}")
            print(f"DATE D'EMPRUNT: {row['date_emp']}")
            print(f"DATE DE RETOUR: {retour}")
            print("-" * 50)


        cursor.close()
    
    def afficher_documents(self):

        cursor = self.connection.cursor(dictionary=True)

        cursor.execute("SELECT * FROM Document")
        resultats = cursor.fetchall()

        print("\n LISTE DES DOCUMENTS")
        print("-" * 50)

        for row in resultats:
            print(f"ID: {row['id_doc']}")
            print(f"Titre: {row['titre']}")
            print(f"Auteur: {row['auteur']}")
            print(f"Catégorie: {row['categorie']}")
            print(f"Type: {row['type_doc']}")
            print(f"Disponible: {row['disponiblite']}")
            print("-" * 50)

        cursor.close()