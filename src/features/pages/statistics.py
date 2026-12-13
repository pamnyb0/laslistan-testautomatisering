from playwright.sync_api import Page, expect


class StatisticsPage:
    def __init__(self, page: Page):
        self.books = page.get_by_test_id("book-count")
        self.favorites = page.get_by_test_id("stars-count")

    # Kontrollerar både katalogens storlek och antalet favoriter.
    def check_counts(self, total: int, selected: int):
        expect(self.books).to_have_text(f"Listan har {total} böcker.")
        expect(self.favorites).to_have_text(
            f"Våra användare har hjärtmarkerat {selected} böcker."
        )
