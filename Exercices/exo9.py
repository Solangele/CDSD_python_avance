class Address():
    def __init__(self, street, city):
        self.street = str(street)
        self.city = str(city)
    def show(self):
        print(self.street)
        print(self.city)


class Person():
    def __init__(self, name, email):
        self.name = name
        self.email= email

    def show(self):
        print(self.name + ' - ' + self.email)


class Contact(Address, Person):
    def __init__(self, name, email, street, city):
        super().__init__(street, city)
        Person.__init__(self, name, email)

    def show(self) :
        Person.show(self) 
        Address.show(self)

class Notebook():
    def __init__(self):
        self.dico = dict()

    def show(self):
        for key, value in self.dico.items() :
            print(f"=== {value.name} ===")
            print(f"{value.name} - {value.email}")
            print(f"{value.street}")
            print(f"{value.city}")

    def add(self, name, email, street, city) :
        self.dico[name] = Contact(name, email, street, city)



notes = Notebook()
notes.add('Alice', '<alice@example.com>', 'Lv 24', 'Sthlm')
notes.show()

# === Alice ===
# Alice - <alice@exemple.fr>
# lv 24
# sthlm