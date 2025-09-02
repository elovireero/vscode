

class Shape:
    def __init__(self, color, filled):
        self.color = color
        self.filled = filled       

    def describe(self):
        print(f"It's is {self.color} and {'filled' if self.filled else 'not filled'}")

class Circle(Shape):
    def __init__(self, color, filled, radius):
        super().__init__(color, filled)
        self.radius = radius
        
class Square(Shape):
    def __init__(self, color, filled, width):
        super().__init__(color, filled)
        self.width = width

class Triangle(Shape):
    def __init__(self, color, filled, widht, height):
        super().__init__(color, filled)
        self.width = widht
        self.height = height

circle = Circle("red", True, 5)
print(circle.color)

square = Square(color="purple", filled = True, width = 6)

circle.describe()