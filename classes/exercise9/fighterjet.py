from classes.exercise9.i_drive import IDrive
from classes.exercise9.i_fly import IFly
class FighterJet(IFly, IDrive):
    def fly(self):
        print("I can fly")

    def drive(self):
        print("I can drive")