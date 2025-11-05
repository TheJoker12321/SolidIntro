from abc import abstractmethod, ABC
from classes.exercise9.ivehicle import IVehicle


class ISail(IVehicle, ABC):
    @abstractmethod
    def sail(self):
        pass
