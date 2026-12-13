import pytest

from src.book import Book
from src.fav_books import FavoriteBooks


# Varje test får en tom favoritlista.
@pytest.fixture
def favorites():
    return FavoriteBooks()


first = Book(1, "Vilhelm Moberg", "Raskens")
second = Book(2, "Vilhelm Moberg", "Utvandrarna")


def test_add_keeps_the_selected_book(favorites):
    favorites.add(first)
    assert favorites.books == [first]


def test_add_same_id_twice_gives_one_favorite(favorites):
    favorites.add(first)
    favorites.add(Book(1, first.author, first.title))
    assert favorites.books == [first]


def test_same_title_with_different_ids_can_be_selected_separately(favorites):
    other = Book(3, "En annan författare", first.title)
    favorites.add(first)
    favorites.add(other)
    assert favorites.books == [first, other]


def test_remove_only_affects_the_chosen_book(favorites):
    favorites.add(first)
    favorites.add(second)
    favorites.remove(first)
    assert favorites.books == [second]


def test_remove_missing_book_leaves_the_list_intact(favorites):
    favorites.add(second)
    favorites.remove(first)
    assert favorites.books == [second]


def test_remove_last_book_twice_leaves_an_empty_list(favorites):
    favorites.add(first)
    favorites.remove(first)
    favorites.remove(first)
    assert favorites.books == []
