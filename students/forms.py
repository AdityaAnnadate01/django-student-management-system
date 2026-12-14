from django import forms
from .models import Student

class StudentForm(forms.ModelForm):

    class Meta:
        model = Student
        fields = ['name', 'age', 'teacher', 'courses']

        error_messages = {
            'name': {
                'required': 'Please enter the student name.'
            },
            'age': {
                'required': 'Please enter the student age.'
            }
        }

        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'age': forms.NumberInput(attrs={'class': 'form-control'}),
            'courses': forms.CheckboxSelectMultiple(
               attrs={'class': 'form-check-input'}
             ),
        }

    def clean_age(self):
        age = self.cleaned_data['age']
        if age <= 0:
            raise forms.ValidationError(
                "Age must be greater than zero."
            )
        return age

    def clean_name(self):
        name = self.cleaned_data['name']
        if name.isdigit():
            raise forms.ValidationError(
                "Student name cannot contain only numbers."
            )
        return name