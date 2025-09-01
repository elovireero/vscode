


doubles = [x * 2 for x in range(1,11)]
triples = [y * 3 for y in range(1, 11)]
squares =  [z * z for z in range (1, 11)]

fruits = ["apple", "orange", "banana", "nut"]
fruits_chars = [fruit[0] for fruit in fruits]

numbers = [1, -2, -3, 4, 5, -6]
positive_nums = [num for num in numbers if num >=0]
even_nums = [num for num in numbers if num % 2 == 0]

print(even_nums)