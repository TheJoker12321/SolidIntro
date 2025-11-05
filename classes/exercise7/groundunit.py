from classes.exercise7.birdunit import BirdUnit


class GroundUnit(BirdUnit):
    @staticmethod
    def fly(self):
        print("I can't fly")