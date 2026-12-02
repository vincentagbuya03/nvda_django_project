from django import forms
from students.models import Student, Teacher


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['name', 'age', 'course', 'year_level', 'email']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'e.g. Juan Dela Cruz'}),
            'age': forms.NumberInput(attrs={'class': 'form-input', 'min': 1, 'max': 120, 'placeholder': 'e.g. 20'}),
            'course': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'e.g. BS Computer Science'}),
            'year_level': forms.NumberInput(attrs={'class': 'form-input', 'min': 1, 'max': 6, 'placeholder': 'e.g. 1'}),
            'email': forms.EmailInput(attrs={'class': 'form-input', 'placeholder': 'e.g. juan@example.com'}),
        }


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
