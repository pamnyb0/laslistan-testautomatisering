from src.book import Book


class FavoriteBooks:
    def __init__(self):
        # Favoriter lagras per id så att samma bok inte kan förekomma två gånger.
        self._selected: dict[int, Book] = {}

    @property
    def books(self) -> list[Book]:
        # Gör om dictionaryns värden till en lista.
        return list(self._selected.values())

    def add(self, book: Book) -> None:
        self._selected[book.id] = book

    def remove(self, book: Book) -> None:
        # None gör att ett saknat id kan hanteras utan fel.
        self._selected.pop(book.id, None)
