tuplex = ("tuple", False, 3.2, 1)
print(tuplex)

tuplex = (4, 6, 1, 8, 3, 1)
print(tuplex)

tuplex = tuplex + (9,)
print(tuplex)

tuple1 = (50, 10, 60, 70, 50)
print(tuple1.count(50))

tuplex = (2, 4, 3, 5, 4, 6, 7, 8, 3, 1)

_slice = tuplex[3:5]
print(_slice)

def pallind(r):
    e = len(r) - 1
    s = 0
    while(s<e):
        if(r[s]!=r[e]):
            return False

        s += 1
        e -= 1
    return True

r = (1, 2, 3, 3, 2, 1)

if(pallind(r)):
    print("The tuple is Flip-Flop")
else:
    print("The tuple is not Flip-Flop")

weather = (1, 1, 1, 0, 1, 1, 0)
sunny = 0
rainy = 0

for i in range(0, 7):
    if(weather[i] == 0):
        rainy += 1
    else:
        sunny +=1

if(sunny>rainy):
    print("Good weather")
else:
    print("Bad weather")