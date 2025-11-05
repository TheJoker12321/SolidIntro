from abc import ABC, abstractmethod
from classes.exercise10.icommsystem import ICommSystem


class ISatelliteComm(ICommSystem, ABC):
    @abstractmethod
    def send_satellite(self):
        pass