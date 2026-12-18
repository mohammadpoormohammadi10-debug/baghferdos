import datetime
import jdatetime
from django import forms
from django.utils import timezone


def jalali_str(value, fmt='%Y/%m/%d'):
    if not value:
        return ''
    if isinstance(value, str):
        return value
    if hasattr(value, 'tzinfo') and value.tzinfo is not None:
        try:
            value = timezone.localtime(value)
        except Exception:
            pass
    if hasattr(value, 'date'):
        value = value.date()
    try:
        return jdatetime.date.fromgregorian(date=value).strftime(fmt)
    except Exception:
        return str(value)


class JalaliDateField(forms.DateField):
    widget = forms.TextInput(attrs={
        'placeholder': 'مثلاً 1403/09/25',
        'class': 'form-input',
        'dir': 'ltr'
    })

    def to_python(self, value):
        if value in self.empty_values:
            return None
        if isinstance(value, datetime.datetime):
            return value.date()
        if isinstance(value, datetime.date):
            return value
        v = str(value).strip().translate(str.maketrans('۰۱۲۳۴۵۶۷۸۹', '0123456789'))
        for fmt in ('%Y/%m/%d', '%Y-%m-%d'):
            try:
                return jdatetime.datetime.strptime(v, fmt).date().togregorian()
            except Exception:
                pass
        raise forms.ValidationError('تاریخ را به شکل ۱۴۰۳/۰۹/۲۵ وارد کنید.')