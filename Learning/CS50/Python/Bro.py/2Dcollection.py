


fruits = ["apple", "orange", "banana", "nut"]
vegetables = ["celery", "carrots", "potatoes"]
meats =["chicken", "fish", "beef"]


groceries= [fruits, vegetables, meats]

for collection in groceries:
    for food in collection:
        print(food, end=" ")
    print()