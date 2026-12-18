from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User
from .models import Profile


def normalize_mobile(value):
    if not value:
        return value
    value = str(value).strip().translate(str.maketrans('۰۱۲۳۴۵۶۷۸۹', '0123456789'))
    value = value.replace(' ', '').replace('-', '')
    if len(value) == 10 and value.startswith('9'):
        value = '0' + value
    return value


class RegisterForm(UserCreationForm):
    error_messages = {
        **UserCreationForm.error_messages,
        'password_mismatch': 'عدم تطابق با تاییدیه رمز عبور',
    }

    email = forms.EmailField(
        required=True,
        label="ایمیل",
        widget=forms.EmailInput(attrs={'class': 'form-input', 'placeholder': 'example@mail.com'})
    )
    mobile = forms.CharField(
        max_length=11,
        required=True,
        label="شماره موبایل",
        widget=forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'مثلاً 09120000001'})
    )

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']
        labels = {
            'username': 'نام کاربری',
            'email': 'ایمیل',
            'password1': 'رمز عبور',
            'password2': 'تکرار رمز عبور',
        }

    def init(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({'class': 'form-input'})

    def clean_mobile(self):
        mobile = normalize_mobile(self.cleaned_data.get('mobile', ''))
        if not mobile.isdigit() or len(mobile) != 11 or not mobile.startswith('09'):
            raise forms.ValidationError("شماره موبایل باید ۱۱ رقم و با ۰۹ شروع شود.")
        if Profile.objects.filter(mobile=mobile).exists():
            raise forms.ValidationError("این شماره موبایل قبلاً ثبت شده است.")
        return mobile

    def clean_email(self):
        email = self.cleaned_data.get('email', '').strip().lower()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("این ایمیل قبلاً ثبت شده است.")
        return email


class LoginForm(AuthenticationForm):
    def init(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].label = 'نام کاربری'
        self.fields['password'].label = 'رمز عبور'
        for field in self.fields.values():
            field.widget.attrs.update({'class': 'form-input'})


class PasswordResetRequestForm(forms.Form):
    email = forms.EmailField(
        label='ایمیل',
        widget=forms.EmailInput(attrs={'class': 'form-input', 'placeholder': 'example@mail.com'})
    )


class PasswordResetVerifyForm(forms.Form):
    code = forms.CharField(
        max_length=6,
        label='کد ۶ رقمی',
        widget=forms.TextInput(attrs={'class': 'form-input', 'placeholder': '123456', 'dir': 'ltr'})
    )


class SetNewPasswordForm(forms.Form):
    password1 = forms.CharField(
        label='رمز عبور جدید',
        widget=forms.PasswordInput(attrs={'class': 'form-input'})
    )
    password2 = forms.CharField(
        label='تکرار رمز عبور جدید',
        widget=forms.PasswordInput(attrs={'class': 'form-input'})
    )

    def clean(self):
        cleaned = super().clean()
        p1 = cleaned or {}.get('password1')
        p2 = cleaned or {}.get('password2')
        if p1 and p2 and p1 != p2:
            raise forms.ValidationError('عدم تطابق با تاییدیه رمز عبور')
        return cleaned