from behave import then


@then("visas en tom lista med information om hur jag får favoriter")
def check_empty(context):
    context.favorites.check_empty()


@then("visas bara följande favoriter i katalogens ordning")
def check_list(context):
    # Hämtar titlarna från Gherkin-tabellen.
    context.favorites.check_titles([row["titel"] for row in context.table])


@then('finns det {count:d} exemplar av "{title}" och inga andra böcker')
def check_only_title(context, count, title):
    if count == 0:
        context.favorites.check_empty()
    else:
        context.favorites.check_titles([title] * count)
