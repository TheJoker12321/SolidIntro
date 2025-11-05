from classes.exercise6.notifier import Notifier


class SMSNotifier(Notifier):
    def send(self, message):
        print("this is the SMS message: ", message, sep="\n")