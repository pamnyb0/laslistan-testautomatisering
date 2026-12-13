import pytest

from src.book_store import BookStore


# Integrationstest med riktiga klasser och tre olika antal klick.
@pytest.mark.parametrize(
    "clicks, selected", [(1, True), (2, False), (3, True)]
)
def test_toggling_one_book_keeps_the_other_favorite(clicks, selected):
    # Arrange: skapa katalogen och två böcker.
    store = BookStore()
    first = store.addBook("Vilhelm Moberg", "Raskens")
    second = store.addBook("Vilhelm Moberg", "Utvandrarna")
    store.toggleFavorite(first.id)

    # Act: växla markeringen på den andra boken.
    for _ in range(clicks):
        store.toggleFavorite(second.id)

    # Assert: kontrollera favoritlistan och att katalogen är oförändrad.
    assert store.favorites.books == ([first, second] if selected else [first])
    assert store.books == [first, second]


def test_two_books_with_the_same_title_are_independent():
    store = BookStore()
    first = store.addBook("Författare A", "Hemresan")
    second = store.addBook("Författare B", "Hemresan")
    store.toggleFavorite(second.id)
    assert store.favorites.books == [second]
    store.toggleFavorite(first.id)
    store.toggleFavorite(second.id)
    assert store.favorites.books == [first]


def test_favorites_do_not_leak_between_stores():
    first = BookStore()
    second = BookStore()
    book = first.addBook("Vilhelm Moberg", "Raskens")
    first.toggleFavorite(book.id)
    assert first.favorites.books == [book]
    assert second.books == []
    assert second.favorites.books == []


def test_invalid_id_cannot_delete_an_existing_favorite():
    store = BookStore()
    book = store.addBook("Vilhelm Moberg", "Raskens")
    store.toggleFavorite(book.id)
    with pytest.raises(KeyError):
        store.toggleFavorite(-1)
    assert store.favorites.books == [book]


def test_adding_a_book_preserves_existing_favorites():
    store = BookStore()
    first = store.addBook("Vilhelm Moberg", "Raskens")
    store.toggleFavorite(first.id)

    second = store.addBook("Selma Lagerlöf", "Gösta Berlings saga")

    assert store.books == [first, second]
    assert store.favorites.books == [first]
