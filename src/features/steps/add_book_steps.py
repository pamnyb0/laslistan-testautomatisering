from behave import then, when


# Decorators kopplar Gherkin-steg till återanvändbara Pythonfunktioner.
@when('jag lägger till "{title}" av "{author}"')
def add_book(context, title, author):
    context.form.fill(title, author)
    context.form.save()


@when('jag skriver "{value}" i fältet "{name}"')
def enter_text(context, value, name):
    context.form.set_field(name, value)


@when('jag tömmer fältet "{name}"')
def clear_field(context, name):
    context.form.set_field(name, "")


@when("jag anger ett mellanslag som titel och en författare")
def enter_blank_title(context):
    context.form.fill(" ", "Vilhelm Moberg")


@then("är formuläret tomt och knappen inaktiv")
def check_reset(context):
    context.form.check_empty()


@then("är knappen för att lägga till en bok {state:w}")
def check_button(context, state):
    enabled = {"aktiv": True, "inaktiv": False}
    context.form.check_submit(enabled[state])
