from abc import abstractmethod, ABC
from classes.exercise10.icommsystem import ICommSystem


class IRadioComm(ICommSystem, ABC):
    @abstractmethod
    def send_radio(self):
        pass