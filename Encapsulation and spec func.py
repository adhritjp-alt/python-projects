# class Myclass:

#     __privatevar = 27

#     def __Privmeth(self):
#         print("I am inside Myclass.")

#     def hello(self):
#         print("Private Variable value", Myclass.__privatevar)

# foo = Myclass()
# foo.hello()
# foo.__Privmeth()

# class Computer:

#     def __init__(self):
#         self.__maxprice = 900

#     def sell(self):
#         print("Selling price: {}".format(self.__maxprice))

#     def setMaxprice(self, price):
#         self.__maxprice = price

# c = Computer()
# c.sell()

# c.__maxprice = 1000
# c.sell()

# c.setMaxprice(1000)
# c.sell()

class Point:
    def __init__(self, x=0, y=0):
        self.x = x
        self.y = y

    def __str__(self):
        return "({0}, {1})".format(self.x, self.y)

p1 = Point(2, 3)
print(p1)