class Family_Member:
    def __init__(self, eye_colour, height_cm):
        self.eye_colour = eye_colour
        self.height_cm = height_cm

    def Show_traits(self):
        print("Eye colour: ", self.eye_colour)
        print("Height (cm): ", self.height_cm)

class Kid(Family_Member):
    def __init__(self, name, age, eye_colour, height_cm):
        self.name = name
        self.age = age
        super().__init__(eye_colour, height_cm)

    def Show_traits(self):
        print("Name: ", self.name)
        print("Age: ", self.age)
        super().Show_traits()

    def Favourite_hobby(self, hobby):
        print(self.name, "loves", hobby)


child = Kid("Maya", 10, "Brown", 140)

child.Show_traits()
child.Favourite_hobby("Painting")

print("Is Kid a subclass of Familymember? ", issubclass(Kid, Family_Member))