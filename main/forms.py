from django import forms
from .models import Review

class ReviewForm(forms.ModelForm):
    phone = forms.CharField(
        label="Номер телефона",
        max_length=20,
        required=False,  # НЕ обязательное
        widget=forms.TextInput(attrs={
            'type': 'tel',
            'placeholder': '0 (___) __-__-__',
            'pattern': r'^\+?\d[\d\s\-\(\)]{7,}\d$',
            'title': 'Введите номер телефона',
            'class': 'form-control',
        })
    )

    comment = forms.CharField(
        label="Комментарий",
        required=False,
        widget=forms.Textarea(attrs={
            'placeholder': 'Ваш комментарий...',
            'rows': 5,
            'class': 'form-control',
        })
    )

    class Meta:
        model = Review
        fields = ['rating', 'comment', 'phone']
        widgets = {
            'rating': forms.RadioSelect(),
        }
