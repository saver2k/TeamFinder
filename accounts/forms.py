from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm, PasswordChangeForm
from .models import User


class RegisterForm(UserCreationForm):
    email = forms.EmailField(label='Электронная почта')
    first_name = forms.CharField(label='Имя', max_length=30)
    last_name = forms.CharField(label='Фамилия', max_length=30)

    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email', 'password1', 'password2']

    def save(self, commit=True):
        user = super().save(commit=False)
        user.username = user.email
        if commit:
            user.save()
        return user


class LoginForm(AuthenticationForm):
    username = forms.EmailField(label='Электронная почта')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].widget.attrs.update({'placeholder': 'Email'})
        self.fields['password'].widget.attrs.update({'placeholder': 'Пароль'})


class ProfileEditForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email', 'avatar', 'bio', 'phone', 'github']
        labels = {
            'first_name': 'Имя',
            'last_name': 'Фамилия',
            'email': 'Электронная почта',
            'avatar': 'Аватар',
            'bio': 'О себе',
            'phone': 'Телефон',
            'github': 'GitHub',
        }


def add_form_class(form_class):
    """Apply Bootstrap-like classes to all form fields."""
    for field in form_class.base_fields.values():
        widget = field.widget
        existing = widget.attrs.get('class', '')
        widget.attrs['class'] = (existing + ' form-control').strip()
    return form_class

RegisterForm = add_form_class(RegisterForm)
LoginForm.base_fields['username'].widget.attrs['class'] = 'form-control'
LoginForm.base_fields['password'].widget.attrs['class'] = 'form-control'
ProfileEditForm = add_form_class(ProfileEditForm)
