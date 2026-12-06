from django import template
from django.template.defaultfilters import floatformat

register = template.Library()


@register.filter
def znak(value):
    """Signed, localized number with two decimals: +5,91 / −7,63."""
    tekst = floatformat(abs(value), 2)
    if value > 0:
        return f'+{tekst}'
    if value < 0:
        return f'−{tekst}'
    return tekst
