

temp = float(input("What is the temperature: "))
is_raining = (input("Is it raining: "))


if is_raining == "No" or "no":
    is_raining = False
else:
    is_raining = True

if temp > 35 or temp < 0 or is_raining:
    print("Cancelled")
else:
    print("All good") 