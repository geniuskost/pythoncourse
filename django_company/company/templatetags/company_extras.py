from django import template

register = template.Library()


@register.filter
def plural_uk(number, forms):
    """{{ 5|plural_uk:"рік,роки,років" }} -> "5 років"."""
    one, few, many = forms.split(',')
    number = int(number)
    if number % 10 == 1 and number % 100 != 11:
        word = one
    elif 2 <= number % 10 <= 4 and not 12 <= number % 100 <= 14:
        word = few
    else:
        word = many
    return f'{number} {word}'
