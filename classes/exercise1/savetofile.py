from classes.exercise1.book import Book


class SaveToFile:
    @staticmethod
    def save_to_file(filename, book: Book):
        with open(filename, "a") as f1:
            f1.write(book.content)