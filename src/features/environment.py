from playwright.sync_api import sync_playwright

from src.features.pages.add_book import AddBookPage
from src.features.pages.catalog import CatalogPage
from src.features.pages.favorites import FavoritesPage
from src.features.pages.navigation import Navigation
from src.features.pages.statistics import StatisticsPage


# Behave kör denna funktion en gång före alla scenarier.
def before_all(context):
    playwright = sync_playwright().start()
    context.add_cleanup(playwright.stop)
    # Headless kör webbläsaren utan synligt fönster.
    context.browser = playwright.chromium.launch(headless=True)
    context.add_cleanup(context.browser.close)
    context.url = "https://tap-vt26-testautomatisering.github.io/exam/"


def before_scenario(context, scenario):
    # Varje scenario får en egen session med den ursprungliga katalogen.
    session = context.browser.new_context()
    # Stänger kontexten efter scenariot, även vid testfel.
    context.add_cleanup(session.close)
    page = session.new_page()
    page.set_default_timeout(5000)
    page.goto(context.url, wait_until="domcontentloaded")
    # Sidobjekten delas mellan stegen via Behaves context.
    context.nav = Navigation(page)
    context.catalog = CatalogPage(page)
    context.form = AddBookPage(page)
    context.favorites = FavoritesPage(page)
    context.stats = StatisticsPage(page)
    context.catalog.wait_until_ready()
