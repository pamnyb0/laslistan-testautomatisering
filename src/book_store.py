from src.book import Book
from src.fav_books import FavoriteBooks


class BookStore:
    def __init__(self, favorites: FavoriteBooks | None = None):
        # Katalogen lagrar böcker med id som nyckel.
        self._catalog: dict[int, Book] = {}
        # En favoritlista kan skickas in, till exempel en mock vid enhetstest.
        self.favorites = favorites if favorites is not None else FavoriteBooks()

    # Returnerar en ny lista utan att exponera själva katalogen.
    @property
    def books(self) -> list[Book]:
        return list(self._catalog.values())

    def addBook(self, author: str, title: str) -> Book:
        # Både författare och titel måste vara ifyllda.
        if not author or not title:
            raise ValueError("Ange både författare och titel.")

        # Varje ny bok får ett eget id. Katalogen saknar borttagning.
        book_id = len(self._catalog) + 1
        book = Book(book_id, author, title)
        self._catalog[book_id] = book
        return book

    def toggleFavorite(self, book_id: int) -> None:
        # Hämtar boken via id. Ett okänt id ger KeyError.
        book = self._catalog[book_id]
        # Växlar mellan att lägga till och ta bort favoriten.
        if book in self.favorites.books:
            self.favorites.remove(book)
        else:
            self.favorites.add(book)
