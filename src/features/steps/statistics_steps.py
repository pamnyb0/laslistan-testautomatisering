from behave import then


# :d läser tal som heltal. Båda böjningarna använder samma stegfunktion.
@then("visar statistiken {total:d} böcker och {selected:d} favorit")
@then("visar statistiken {total:d} böcker och {selected:d} favoriter")
def check_counts(context, total, selected):
    context.stats.check_counts(total, selected)
