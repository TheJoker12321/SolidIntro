from classes.exercise4.shape import Shape
from math import pi

class Circle(Shape):
    def __init__(self, r):
        self.r = r

    def area(self):
        return pi * self.r ** 2
