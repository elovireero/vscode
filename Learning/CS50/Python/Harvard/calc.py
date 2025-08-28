def power(n, exp):
    return n ** exp

def square(n):
    return n * n

x = input("Enter a number: ").strip()

if "square" in x.lower():
    # Handle input like 'square 2'
    try:
        n = float(x.lower().replace("square", "").strip())
        result = square(n)
        print(f"Square of {n} is {result}")
    except ValueError:
        print("Please enter a valid number after 'square'.")
elif "^" in x:
    # Handle input like '2^' (ask for exponent, do not ask for second number)
    try:
        n = float(x.replace("^", "").strip())
        exp = float(input("Enter the exponent: "))
        result = power(n, exp)
        print(f"{n} to the power of {exp} is {result}")
        print(f"Rounded result: {round(result, 3)}")
    except ValueError:
        print("Please enter valid numbers for base and exponent.")
else:   
    try:
        x = float(x)
        y = float(input("Enter another number: "))
        mark = input("Enter an operator (+, -, *, /, ^): ")

        if mark == "+":
            result = x + y
        elif mark == "-":
            result = x - y
        elif mark == "*":
            result = x * y
        elif mark == "/":
            result = x / y
        elif mark == "^":
            exp = float(input("Enter the exponent: "))
            result = power(x, exp)
        else:
            result = "Invalid operator"

        if isinstance(result, (int, float)):
            z = round(result, 3)
            print(f"Rounded result: {z}")
        print(f"Answer is: {x} {mark} {y} = {result}")
        if result == 69:
            print("Noice!")
    except ValueError:
        print("Please enter valid numbers.")