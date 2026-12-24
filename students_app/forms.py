from django import forms
from .models import Student


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['first_name', 'last_name', 'email', 'age', 'course']
        widgets = {
            'first_name': forms.TextInput(attrs={'placeholder': 'შეიყვანეთ სახელი'}),
            'last_name': forms.TextInput(attrs={'placeholder': 'შეიყვანეთ გვარი'}),
            'email': forms.EmailInput(attrs={'placeholder': 'მაგ. student@example.com'}),
            'age': forms.NumberInput(attrs={'placeholder': 'ასაკი (16–60)', 'min': 16, 'max': 60}),
            'course': forms.TextInput(attrs={'placeholder': 'შეიყვანეთ კურსის დასახელება'}),
        }
