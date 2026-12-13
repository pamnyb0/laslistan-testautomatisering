from playwright.sync_api import Page, expect


class FavoritesPage:
    def __init__(self, page: Page):
        self.message = page.get_by_role("main").get_by_role("paragraph")
        self.items = page.get_by_test_id("book-list").get_by_role("listitem")

    def check_empty(self):
        expect(self.message).to_have_text(
            "När du valt, kommer dina favoritböcker att visas här."
        )
        expect(self.items).to_have_count(0)

    def check_titles(self, titles: list[str]):
        expect(self.message).to_have_text("Dina favoriter:")
        # Kontrollerar hela listan, inklusive ordningen.
        expect(self.items).to_have_text(titles)
