from abc import abstractmethod, ABC
from classes.exercise9.ivehicle import IVehicle


class IDrive(IVehicle, ABC):
    @abstractmethod
    def drive(self):
        pass