from classes.exercise6.notifier import Notifier


class EmailNotifier(Notifier):
    def send(self, message):
        print("this is the email message:", message, sep="\n")
