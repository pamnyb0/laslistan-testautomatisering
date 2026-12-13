import re

from playwright.sync_api import Page, expect


class CatalogPage:
    def __init__(self, page: Page):
        self.main = page.get_by_role("main")
        # Regex hittar alla hjärtan vars test-id börjar med star-.
        self.hearts = self.main.get_by_test_id(re.compile("^star-"))

    def wait_until_ready(self):
        expect(self.hearts.first).to_be_attached()

    def row(self, title: str, author: str):
        # Escape gör att specialtecken i boktitlar tolkas bokstavligt.
        description = re.escape(f'"{title}", {author}')
        return self.main.get_by_text(re.compile(description + "$"))

    def heart(self, title: str, author: str | None = None):
        # Vid lika titlar har hjärtana samma test-id. Avgränsa då till rätt författare.
        scope = self.row(title, author) if author else self.main
        return scope.get_by_test_id(f"star-{title}")

    def toggle(self, title: str, author: str | None = None):
        self.heart(title, author).click()
        self.move_away()

    def double_click(self, title: str):
        self.heart(title).dblclick()
        self.move_away()

    def hover_book(self, title: str, author: str):
        self.row(title, author).hover()

    def move_away(self):
        self.main.get_by_role("heading").hover()

    def check_preview(self, title: str):
        # Ett hjärta med opacity 0 kan ändå räknas som synligt av Playwright.
        expect(self.heart(title)).to_have_css("opacity", "0.65")

    def check_selected(self, title: str, selected: bool, author: str | None = None):
        # Utanför raden syns bara ett valt hjärta, även efter att animationen tagit slut.
        expect(self.heart(title, author)).to_have_css(
            "opacity", "1" if selected else "0"
        )

    def check_book(self, title: str, author: str):
        expect(self.row(title, author)).to_be_visible()
        expect(self.heart(title, author)).to_have_role("button")

    def check_missing_book(self, title: str):
        expect(self.heart(title)).to_have_count(0)
        expect(self.main.get_by_text(f'"{title}",')).to_have_count(0)

    def check_count(self, count: int):
        expect(self.hearts).to_have_count(count)

    def select_all(self):
        for heart in self.hearts.all():
            heart.click()

    def check_copies(self, title: str, author: str, count: int):
        expect(self.row(title, author)).to_have_count(count)
