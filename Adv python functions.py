items = ["pencil", "eraser", "Notebook", "Sharpner", "glue"]
stock_counts = [12, 0, 8, 5, 3]

inventory = {item : count for item, count in zip(items, stock_counts)}
print("Full inventory : ", inventory)

in_stock_items = [item for item in items if inventory[item] > 0]
print("Items in stock : ", in_stock_items)

choosen_item = input("Which item do you want to buy ?")

if choosen_item not in inventory or inventory[choosen_item] == 0:
    print(choosen_item, "is out of stock! Stopping th checker.")
    exit()

prices = [10, 5, 40, 15, 20]
markup = int(input("Enter the markup amount to add to every price! : "))

marked_up_price = list(map(lambda p : p + markup, prices))
print("Marked up prices : ", marked_up_price)

item_index = items.index(choosen_item)
choosen_price = marked_up_price[item_index]
print("Price of ", choosen_item , "after markup : ", choosen_price)

inventory[choosen_item] = inventory[choosen_item] - 1
print(choosen_item, "Purchased! Remaining stock : ", inventory[choosen_item])

print("===== SCHOOL STORE INVENTORY CHECKER =====")
print("Item bought : ", choosen_item)
print("Price paid : ", choosen_price)
print("Updated inventory : ", inventory)
print("=========================================")