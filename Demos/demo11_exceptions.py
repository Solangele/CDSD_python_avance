
try:
    age = int(input("Saisir votre âge :"))
    print(f"L'âge saisie est {age}.")
except:
    print("Saisie invalide !")
finally:
    print("Fin du test")


try:
    age = int(input("Saisir votre âge :"))

    if age < 0 or age > 120 :
        raise Exception("Erreur lors de la saisie d'âge !")
except ValueError:
    print("Saisie invalide !")
except Exception as e:
    print("Une autre exception a été levée")
    print(e)
else:
    print("La saisie s'est bien passée.")
finally:
    print("Fin du test")


class AgeException(Exception) :
    def __init__(self, age, message):
        self.age = age
        self.message = message


try:
    age = int(input("Saisir votre âge :"))
    if age < 0 or age > 120 :
        raise Exception("Erreur lors de la saisie d'âge !")
except AgeException:
    print("Age invalide !")
except Exception:
    print("Format de saisie invalide !")
finally:
    print("Fin du test")

# Saisir votre âge :20
# L'âge saisie est 20.
# Fin du test
# Saisir votre âge :20
# La saisie s'est bien passée.
# Fin du test
# Saisir votre âge :-5
# Format de saisie invalide !
# Fin du test