def hello(to="World"):
    print(f"Hello:", to)

hello()
name = input("What's your name? ").title().strip()
hello(name)
