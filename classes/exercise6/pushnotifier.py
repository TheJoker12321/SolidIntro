from classes.exercise6.notifier import Notifier


class PushNotifier(Notifier):
    def send(self, message):
        print("this is the message: ", message, sep="\n")
