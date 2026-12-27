class familymember:
    def __init__(self, eyecolour, tall):
        self.eyecolour=eyecolour
        self.tall=tall
    def sharetraits(self):
        print('The eyecolour is', self.eyecolour)
        print('The hight is', self.tall)
class kid(familymember):
    def __init__(self, name, age, eyecolour, tall):
        self.name=name
        self.age=age
        super().__init__(eyecolour,tall)
    def sharetraits(self):
        super().sharetraits()
        print('the name is', self.name)
        print('the age is', self.age)

Aarav=kid('Aarav', 12, 'Black', 160)
Aarav.sharetraits()
print(issubclass(kid, familymember))