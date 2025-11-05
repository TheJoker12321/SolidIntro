from abc import ABC, abstractmethod

from classes.exercise10.icommsystem import ICommSystem


class IMorseComm(ICommSystem, ABC):
    @abstractmethod
    def sendmorsecode(self):
        pass