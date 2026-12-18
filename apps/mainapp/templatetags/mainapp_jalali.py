from django import template
from apps.mainapp.jalali import jalali_str

register = template.Library()


@register.filter
def jalali(value, fmt='%Y/%m/%d'):
    return jalali_str(value, fmt)