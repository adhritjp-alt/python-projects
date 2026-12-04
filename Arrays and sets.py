basket1 = {"apple", "banana", "mango", "apple", "grape"}
basket2 = {"mango", "kiwi", "banana", "kiwi"}
print("Basket 1 : ", basket1)
print("Basket 2 : ", basket2)

basket1.add("Orange")
print("Basket 1 after adding Orange : ", basket1)

common_fruits = basket1.intersection(basket2)
print("Fruits in both baskets : ", common_fruits)

import array as arr
fruits_count = arr.array("i", [3, 5, 4, 2])
print("Fruits count array : ", fruits_count)

fruits_count.insert(0, 1)
fruits_count.append(6)
print("Fruit count after adding items : ", fruits_count)

count_of_4 = fruits_count.count(4)
print("Number of times 4 appears : ", count_of_4)

fruits_count.reverse()
print("Reversed fruit count array : ", fruits_count)

print("")
print("===== CLASS FRUIT BASKET ORGANIZER =====")
print("Basket 1 : ", basket1)
print("Basket 2 : ", basket2)
print("Shared fruits : ", common_fruits)
print("Fruit counts : ", fruits_count)
print("========================================")