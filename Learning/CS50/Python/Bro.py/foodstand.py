menu = {"pizza": 6.99,
        "assjuice": 3.00,
        "sockmoisture": 6.99,
        "börger": 9.99,
        "noodles": 13.65,
        "aisu kreamy": 5.99}



cart = []
total = 0


print()
print("----------------MÄNY----------------")
for key, value in menu.items():
    print(f"{key:16}: {value:.2f}€")
print("----------------MÄNY----------------")
print()


while True:
    food = input("Select an item (q to Quit): ").lower()
    if food == "q":
        break
    elif menu.get(food) is not None:
        cart.append(food)
print("----------------CONFIRM ORDER----------------")


for food in cart:
    total += menu.get(food)
    print(food, end=" ")


print()
print(f"Total is: {total:.2f} €")