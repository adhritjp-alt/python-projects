class pet:
    print("Hi, I am a pet profile class.")

pet_object = pet()

class PetProfile:

    catogery = "Pet"

    def __init__(self, name, animal_type, age, favourite_food):
        self.name = name
        self.animal_type = animal_type
        self.age = age
        self.favourite_food = favourite_food

pet1 = PetProfile("Buddy", "Dog", 4, "Biscuits")
pet2 = PetProfile("Milo", "Cat", 3, "Fish")

print("Buddy is a {}".format(pet1.catogery))
print("Milo is also a {}".format(pet2.catogery))

print("{} is a {} and is {} years old".format(pet1.name, pet1.catogery, pet1.age))
print("{} likes eating {}".format(pet1.name, pet1.favourite_food))

print("{} is a {} and is {} years old".format(pet2.name, pet2.catogery, pet2.age))
print("{} likes eating {}".format(pet2.name, pet2.favourite_food))