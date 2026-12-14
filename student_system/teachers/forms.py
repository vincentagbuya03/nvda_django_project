from django import forms
from teachers.models import Teacher


class TeacherForm(forms.ModelForm):
    class Meta:
        model = Teacher
        fields = ['name', 'department', 'subject', 'email']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'e.g. Maria Santos'}),
            'department': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'e.g. Computer Studies'}),
            'subject': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'e.g. Data Structures'}),
            'email': forms.EmailInput(attrs={'class': 'form-input', 'placeholder': 'e.g. maria@example.com'}),
        }
