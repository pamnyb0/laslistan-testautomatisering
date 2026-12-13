from unittest.mock import create_autospec

import pytest

from src.book_store import BookStore
from src.fav_books import FavoriteBooks


# Fixture skapar en ny katalog inför varje test.
@pytest.fixture
def store():
    # Testa katalogen utan att köra den riktiga favoritlistans metoder.
    favorites = create_autospec(FavoriteBooks, instance=True)
    return BookStore(favorites)


def test_add_book_saves_author_and_title_in_the_right_order(store):
    book = store.addBook("Selma Lagerlöf", "Gösta Berlings saga")
    assert book.author == "Selma Lagerlöf"
    assert book.title == "Gösta Berlings saga"
    assert store.books == [book]
    store.favorites.add.assert_not_called()


def test_add_book_assigns_distinct_ids_even_for_identical_titles(store):
    first = store.addBook("Vilhelm Moberg", "Raskens")
    second = store.addBook("Vilhelm Moberg", "Raskens")
    assert first.id != second.id
    assert store.books == [first, second]


# Samma test körs med tre kombinationer av tomma fält.
@pytest.mark.parametrize("author, title", [("", "Raskens"), ("Moberg", ""), ("", "")])
def test_add_book_rejects_empty_fields_without_changing_the_catalog(
    store, author, title
):
    with pytest.raises(ValueError):
        store.addBook(author, title)
    assert store.books == []


def test_toggle_sends_only_the_selected_book_to_add(store):
    store.addBook("Vilhelm Moberg", "Raskens")
    selected = store.addBook("Vilhelm Moberg", "Utvandrarna")
    store.favorites.books = []
    store.toggleFavorite(selected.id)
    # Mocken kontrollerar att rätt metod anropades med rätt bok.
    store.favorites.add.assert_called_once_with(selected)
    store.favorites.remove.assert_not_called()


def test_toggle_removes_a_book_already_in_favorites(store):
    selected = store.addBook("Vilhelm Moberg", "Raskens")
    store.favorites.books = [selected]
    store.toggleFavorite(selected.id)
    store.favorites.remove.assert_called_once_with(selected)
    store.favorites.add.assert_not_called()


def test_unknown_id_leaves_favorites_untouched(store):
    store.addBook("Vilhelm Moberg", "Raskens")
    # Testet förväntar sig ett fel för ett okänt id.
    with pytest.raises(KeyError):
        store.toggleFavorite(999)
    store.favorites.add.assert_not_called()
    store.favorites.remove.assert_not_called()
