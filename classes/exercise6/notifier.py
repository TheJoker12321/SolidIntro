from abc import abstractmethod, ABC


class Notifier(ABC):
    def send(self, message):
        pass