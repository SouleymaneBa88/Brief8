import bcrypt
from base_data import DataBase
# from main import Menu

class authentification:

    def __init__(self):
        self.db = DataBase()
        self.connection = self.db.get_connection()
        # self,menu = Menu()

    def hash_password(self,password):
        return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
    
    def veryfi_password(self,password,hash_password):
        return bcrypt.checkpw(password.encode('utf-8'), hash_password.encode('utf-8'))
    
    def inscription(self):
        print("Inscripstion")
        cursor = self.connection.cursor()
        while True:
            nom = input("Nom : ")
            prenom = input("Prenom : ")
            email = input("Email : ")
            pasword = input("Password : ")
            password_hash = self.hash_password(pasword)
            post = input("Post : ")
            cursor.execute("SELECT * FROM users WHERE email_user = %s", (email,))
            user = cursor.fetchone()

            if user:
                print("Cet email existe déjà.")
                return False
            else:
                cursor.execute("""
                    INSERT INTO users(nom_user, prenom_user, email_user, password_user, post)
                    VALUES (%s, %s, %s, %s, %s)
                """, (nom, prenom, email, password_hash, post))
                self.connection.commit()
                break
    
    def connexion(self):
        print("Connexion")
        cursor = self.connection.cursor(dictionary=True)
        
        email = input("Email : ")
        password = input("Password : ")

        cursor.execute(""" 
                        select * from users where email_user = %s
                         """,
                         (email,))
        resultat = cursor.fetchone()
        
        if not resultat:
            print("Aucun compte associe a cet email")
            return None
        
        
        if not self.veryfi_password(password,resultat['password_user']):
            print("Mot de passe incorrect .")
            return None
        
        print(f"Bienvenu {resultat['prenom_user']} {resultat['post']}")
        print("-"*40)
        return resultat['id_user'], resultat['post'] 
    

# connect = authentification()
# if connect:
#     connect.inscription()
#     print("inscription avec succes!")
    


            