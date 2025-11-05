from abc import abstractmethod, ABC
from classes.exercise8.ISoldier import ISoldier


class IAirSupportCaller(ISoldier, ABC):
    @abstractmethod
    def call_air_support(self):
        pass