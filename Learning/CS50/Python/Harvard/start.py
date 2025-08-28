
name = input("What's your name? ").strip().title()

print(f"Hello, {name}!")

while True:
    age =input("How old are you? ")
    if age.isdigit():
        break
    print("Please enter a valid number for age.")

print(f"You are {age} years old.", end="")
if age == "69":
    print(" Noice")
elif age == "42":
    print("The answer to the ultimate question of life, the universe and everything.")
else:
    input(" Press enter to continue ->")
    print("Nice job!")


