from django import forms
from .models import Message


class ContactForm(forms.ModelForm):
    class Meta:
        model = Message
        fields = ['Full_Name', 'Email', 'Subject', 'Message_Text']
        widgets = {
            'Full_Name': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'نام و نام خانوادگی'
            }),
            'Email': forms.EmailInput(attrs={
                'class': 'form-input',
                'placeholder': 'آدرس ایمیل',
                'dir': 'ltr'
            }),
            'Subject': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'موضوع پیغام'
            }),
            'Message_Text': forms.Textarea(attrs={
                'class': 'form-input',
                'rows': 4,
                'placeholder': 'متن پیغام خود را بنویسید...'
            }),
        }
        labels = {
            'Full_Name': 'نام و نام خانوادگی',
            'Email': 'آدرس ایمیل',
            'Subject': 'موضوع پیغام',
            'Message_Text': 'متن پیغام',
        }