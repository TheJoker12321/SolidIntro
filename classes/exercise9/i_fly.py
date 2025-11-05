from abc import abstractmethod, ABC
from classes.exercise9.ivehicle import IVehicle


class IFly(IVehicle, ABC):
    @abstractmethod
    def fly(self):
        pass