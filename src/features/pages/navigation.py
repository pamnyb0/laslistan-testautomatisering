import re

from playwright.sync_api import Page, expect


class Navigation:
    # Kopplar vyns namn till motsvarande test-id.
    buttons = {
        "Katalog": "catalog",
        "Lägg till bok": "add-book",
        "Mina böcker": "favorites",
        "Statistik": "statistics",
    }

    def __init__(self, page: Page):
        self.page = page
        self.content = {
            "Katalog": page.get_by_text(
                "Sidan för dig som gillar att läsa. Välj dina favoriter.", exact=True
            ),
            "Lägg till bok": page.get_by_test_id("add-input-title"),
            "Mina böcker": page.get_by_role("main").get_by_text(
                re.compile("När du valt,|Dina favoriter:")
            ),
            "Statistik": page.get_by_test_id("book-count"),
        }

    def open(self, view: str):
        self.page.get_by_test_id(self.buttons[view]).click()
        expect(self.content[view]).to_be_visible()

    def reload(self):
        self.page.reload(wait_until="domcontentloaded")

    def check_view(self, current: str):
        expect(
            self.page.get_by_role("heading", name="Läslistan", exact=True)
        ).to_be_visible()
        for name, test_id in self.buttons.items():
            button = self.page.get_by_test_id(test_id)
            expect(button).to_have_text(name)
            expect(button).to_be_visible()
            # Endast den aktuella vyn ska visas och dess knapp vara inaktiv.
            if name == current:
                expect(button).to_be_disabled()
                expect(self.content[name]).to_be_visible()
            else:
                expect(button).to_be_enabled()
                expect(self.content[name]).to_be_hidden()
