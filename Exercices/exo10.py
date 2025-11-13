# class LoginException(Exception) :
#     pass

# class MdpException(Exception) :
#     pass
        
# while True :
#     try:
#         login = input("Veuillez entrer un login SVP (celui-ci ne doit posséder que des lettre minuscules) :")

#         if not login.isalpha() or not login.islower() :
#             raise LoginException("Le login ne doit contenir que des lettres minuscules !")

#     except Exception as e:
#         print(e)

#     try:
#         mdp = input("Veuillez entrer un mot de passe SVP (celui-ci ne doit posséder que des chiffres) :")

#         if not login.isdigit() :
#             raise MdpException("Le mot de passe ne doit posséder que des nombres !")
        
#     except Exception as e :
#         print(e)

#     else :
#         print("saisie correcte !")

#     finally : 
#         print("Fin de la saisie !")
#         exit()




# except ValueError:
#     print("Saisie invalide !")
# except Exception as e:
#     print("Une autre exception a été levée")
#     print(e)
# else:
#     print("La saisie s'est bien passée.")
# finally:
#     print("Fin du test")

class InvalidLogException(Exception):
    def __init__(self, message, log):
        self.message = message
        self.log = log

    def display_exception(self):
        print(f"{self.message} : {self.log}")

class InvalidPasswordException(Exception):
    pass


def input_log():
    log = input("Veuillez entrer un login SVP (celui-ci ne doit posséder que des lettres minuscules) : ")

    if log.isalpha():
        if log.islower():
            return log
        else:
            raise InvalidLogException("Il ne dois y avoir que des minuscules dans le login !", log)
    else:
        raise InvalidLogException("Il ne doit y avoir que des lettres dans le login !", log)
    
def input_password():
    password = input("Veuillez entrer un mot de passe SVP (celui-ci ne doit posséder que des chiffres) : ")
    if password.isdigit():
        return password
    else:
        raise InvalidPasswordException("Le mot de passe ne dois posséder que des nombres !")
    
def login():
    while True: 
        try:
            log = input_log()
            password = input_password()
        except InvalidLogException as e:
            print(e)
        except InvalidPasswordException as e: 
            print(e)
        else: 
            return (log, password)
        

log, password = login()
print(f"Bienvenue à {log}, votre mot de passe est {password}")





