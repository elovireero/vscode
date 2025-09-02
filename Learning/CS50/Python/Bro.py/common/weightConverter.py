

weight = float(input("Enter your weight: "))
unit = input("Kilograms or pounds?(Kg or Lbs): ")

if unit == "Kg":
    weight = weight * 2.205
    unit = "Lbs"
    print(f"Your weigth is: {round(weight, 1)} {unit}")
elif unit == "Lbs":
    weight = weight / 2.205
    unit = "Kg"
    print(f"Your weigth is: {round(weight, 1)} {unit}")
else:
    print(f"{unit} was not valid")

