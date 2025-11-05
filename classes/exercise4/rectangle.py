from classes.exercise4.shape import Shape


class Rectangle(Shape):
    def __init__(self, length, width):
        self.width = width
        self.length = length

    def area(self):
        return self.length * self.width