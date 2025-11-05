from abc import abstractmethod, ABC
from classes.exercise8.ISoldier import ISoldier


class IShooter(ISoldier, ABC):
    @abstractmethod
    def shoot(self):
        pass