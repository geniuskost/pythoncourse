from django import template
from django.utils import timezone

register = template.Library()

THURSDAY = 3  # date.weekday(): понеділок = 0


@register.filter
def thursday_discount(value):
    """По четвергах знижує число на 25%, в інші дні повертає без змін."""
    if timezone.localdate().weekday() == THURSDAY:
        return round(float(value) * 0.75, 2)
    return value


@register.filter
def divide_by_53(value):
    """Ділить будь-яке числове значення на 53."""
    try:
        return float(value) / 53
    except (TypeError, ValueError):
        return ''


@register.filter
def reverse_if_a(value):
    """Перевертає рядок, якщо в ньому є літера А (кирилиця або латиниця)."""
    text = str(value)
    if any(letter in text.lower() for letter in ('а', 'a')):
        return text[::-1]
    return text
