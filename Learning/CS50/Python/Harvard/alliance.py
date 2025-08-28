

name = input("What's your name? ").strip().title()

match name:
    case "Obi-Wan Kenobi" | "Yoda" | "Luke Skywalker":
        print(f"What's up, {name}! May the Force be with you.")
    case "V":
        gender = input(f"Greetings {name}, enter your gender (M/F): ")
        if gender.lower() == "m":
            print("Welcome back Vincent!")
        elif gender.lower() == "f":
            print("Welcome back Valerie!")
        else:
            print("Invalid")
    case _:
        print(f"You look like a fuckable piece of meat!")

