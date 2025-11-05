from abc import abstractmethod, ABC
from classes.exercise8.ISoldier import ISoldier


class INavigator(ISoldier, ABC):
    @abstractmethod
    def navigate(self):
        pass