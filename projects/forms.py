from django import forms
from .models import Project


class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = ['title', 'description', 'status']
        labels = {
            'title': 'Название проекта',
            'description': 'Описание проекта',
            'status': 'Статус',
        }
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Введите название проекта'}),
            'description': forms.Textarea(attrs={'rows': 6, 'placeholder': 'Опишите ваш проект...'}),
        }


# Apply CSS class to all fields
for field in ProjectForm.base_fields.values():
    field.widget.attrs['class'] = field.widget.attrs.get('class', '') + ' form-control'
