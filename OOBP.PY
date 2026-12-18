class Student:
    grade = 10
    print("Hi I am a student of grade", grade)

ob = Student()

class Vehicle:
    def __init__(self, max_speed, mileage):
        self.max_speed = max_speed
        self.mileage = mileage


ModelX = Vehicle(240, 18)

print("Model max speed : ", ModelX.max_speed)
print("Model mileage : ", ModelX.mileage)

class Parrot:

    species = "Bird"

    def __init__(self, name, age):
        self.age = age
        self.name = name

blu = Parrot("blu", 10)
woo = Parrot("woo", 15)

print("blu is a {}".format(blu.species))
print("woo is also a {}".format(woo.species))

print("{} is {} years old".format(blu.name, blu.age))
print("{} is {} years old".format(woo.name, woo.age))