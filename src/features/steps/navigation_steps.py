from behave import given, then, when


@given('att jag befinner mig i "{view}"')
def start_in_view(context, view):
    # Katalogen är redan öppen när ett scenario startar.
    if view != "Katalog":
        context.nav.open(view)
    context.nav.check_view(view)


@when('jag öppnar "{view}"')
def open_view(context, view):
    context.nav.open(view)


@then('är "{view}" den enda aktiva vyn')
def check_view(context, view):
    context.nav.check_view(view)


@when("jag laddar om sidan")
def reload_page(context):
    context.nav.reload()
