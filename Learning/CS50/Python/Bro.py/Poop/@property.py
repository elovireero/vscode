

class Rectagle:
    def __init__(self, width, height):
        self._width = width
        self._height = height


    @property
    def width(self):
        return f"{self._width:.1f}cm"

    @property
    def height(self):
        return f"{self._height:.1f}cm"
    
    @width.setter
    def width(self, new_width):
        if new_width > 0:
            self._width = new_width
        else:
            print("Width must be greater than zero")

    @height.setter
    def height(self, new_height):
        if new_height > 0:
            self.height = new_height
        else:
            print("Height must be greater than zero")

    @height.deleterd
    def width(self):
        del self._height
        print("Height has been deleted")

rectagle = Rectagle(3,4)

print(f"{rectagle.height}")
print(f"{rectagle.width}")