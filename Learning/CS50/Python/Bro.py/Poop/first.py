from car import Car


car1 = Car("Corolla", 2000, "Silver", False)
car2 = Car("Volvo", 2019, "White", False)
car3 = Car("Toyota", 2011, "Blue", True )

#print(car2.model)
#print(car2.year)
#print(car2.color)
#print(car2.for_sale)

#car2.describe()

car2.drive()
print(Car.num_cars)
