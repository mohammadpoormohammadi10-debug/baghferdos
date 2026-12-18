from django import forms
from .models import Memory
from apps.mainapp.jalali import JalaliDateField


class MemoryForm(forms.ModelForm):
    Memory_Date = JalaliDateField(label='تاریخ خاطره')

    class Meta:
        model = Memory
        fields = ['Title', 'Memory_Date', 'Memory_Text', 'Main_Image', 'Video_File']
        widgets = {
            'Title': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'عنوان خاطره را وارد کنید'
            }),
            'Memory_Text': forms.Textarea(attrs={
                'rows': 6,
                'class': 'form-input',
                'placeholder': 'متن خاطره خود را بنویسید...'
            }),
            'Main_Image': forms.FileInput(attrs={'class': 'form-input'}),
            'Video_File': forms.FileInput(attrs={'class': 'form-input'}),
        }
        labels = {
            'Title': 'عنوان خاطره',
            'Memory_Date': 'تاریخ خاطره',
            'Memory_Text': 'متن خاطره',
            'Main_Image': 'تصویر خاطره (اختیاری)',
            'Video_File': 'فیلم خاطره (اختیاری)',
        }