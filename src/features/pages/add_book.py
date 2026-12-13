from playwright.sync_api import Page, expect


class AddBookPage:
    def __init__(self, page: Page):
        # Locators hittar fälten via etiketter och knappen via test-id.
        self.title = page.get_by_label("Titel", exact=True)
        self.author = page.get_by_label("Författare", exact=True)
        self.submit = page.get_by_test_id("add-submit")

    def fill(self, title: str, author: str):
        self.title.fill(title)
        self.author.fill(author)

    def check_submit(self, enabled: bool):
        expect(self.submit).to_have_text("Lägg till ny bok")
        if enabled:
            expect(self.submit).to_be_enabled()
        else:
            expect(self.submit).to_be_disabled()

    def save(self):
        self.check_submit(True)
        self.submit.click()

    # Efter sparning ska formuläret vara tomt och knappen inaktiv.
    def check_empty(self):
        expect(self.title).to_have_value("")
        expect(self.author).to_have_value("")
        self.check_submit(False)

    def set_field(self, name: str, value: str):
        fields = {"Titel": self.title, "Författare": self.author}
        fields[name].fill(value)
