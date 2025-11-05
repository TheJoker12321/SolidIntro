from classes.exercise7.birdunit import BirdUnit


class FlyingUnit(BirdUnit):
    @staticmethod
    def fly(self):
        print("I can fly")