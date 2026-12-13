from behave import then, when


@then("innehåller katalogen följande böcker utan favoritmarkering")
def check_catalog(context):
    context.catalog.check_count(len(context.table.rows))
    # Läser förväntade böcker direkt från tabellen i feature-filen.
    for row in context.table:
        title, author = row["titel"], row["författare"]
        context.catalog.check_book(title, author)
        context.catalog.check_selected(title, False, author)


@then('finns boken "{title}" av "{author}" i katalogen')
def check_book(context, title, author):
    context.catalog.check_book(title, author)


@then("innehåller katalogen {count:d} böcker")
def check_size(context, count):
    context.catalog.check_count(count)


@when('jag väljer hjärtat på raden för "{title}" av "{author}"')
def toggle_by_author(context, title, author):
    context.catalog.toggle(title, author)


@when('jag klickar på hjärtat för "{title}"')
def toggle_once(context, title):
    context.catalog.toggle(title)


@when('jag gör {count:d} klick på hjärtat för "{title}"')
def toggle_repeatedly(context, count, title):
    for _ in range(count):
        context.catalog.toggle(title)


@when("jag markerar alla böcker i katalogen")
def select_all(context):
    context.catalog.select_all()


# Samma funktion kan kontrollera hjärtan med eller utan författare.
@then('är hjärtat på raden för "{title}" av "{author}" {state:w}')
@then('är hjärtat för "{title}" {state:w}')
def check_heart(context, title, state, author=None):
    selected = {"markerat": True, "omarkerat": False}
    context.catalog.check_selected(title, selected[state], author)


@then('finns det {count:d} rader för "{title}" av "{author}"')
def check_copies(context, count, title, author):
    context.catalog.check_copies(title, author, count)


@when('jag pekar på raden för "{title}" av "{author}"')
def hover_book(context, title, author):
    context.catalog.hover_book(title, author)


@when("jag flyttar bort pekaren från böckerna")
def move_away(context):
    context.catalog.move_away()


@then('visas en svagare markering för "{title}"')
def check_preview(context, title):
    context.catalog.check_preview(title)


@when('jag dubbelklickar på hjärtat för "{title}"')
def double_click(context, title):
    context.catalog.double_click(title)


@then('saknas boken "{title}" i katalogen')
def check_missing_book(context, title):
    context.catalog.check_missing_book(title)
