import re

from django import forms
from django.core.exceptions import ValidationError

from .models import User


class RegistrationForm(forms.ModelForm):
    password = forms.CharField(label='Пароль', widget=forms.PasswordInput)
    password_repeat = forms.CharField(label='Повтор пароля', widget=forms.PasswordInput)
    consent = forms.BooleanField(label='Согласен(а) на обработку персональных данных')

    class Meta:
        model = User
        fields = ('full_name', 'username', 'email')
        labels = {
            'full_name': 'ФИО',
            'username': 'Логин',
            'email': 'Email',
        }

    def clean_full_name(self):
        full_name = self.cleaned_data['full_name'].strip()
        if not re.fullmatch(r'[А-Яа-яЁё\- ]+', full_name):
            raise ValidationError('ФИО: только кириллические буквы, дефис и пробелы')
        return full_name

    def clean_username(self):
        username = self.cleaned_data['username'].strip()
        if not re.fullmatch(r'[A-Za-z\-]+', username):
            raise ValidationError('Логин: только латинские буквы и дефис')
        if User.objects.filter(username__iexact=username).exists():
            raise ValidationError('Такой логин уже занят')
        return username

    def clean_email(self):
        email = self.cleaned_data['email'].strip()
        if User.objects.filter(email__iexact=email).exists():
            raise ValidationError('Пользователь с таким email уже зарегистрирован')
        return email

    def clean_password(self):
        password = self.cleaned_data['password']
        if not password:
            raise ValidationError('Введите пароль')
        return password

    def clean(self):
        cleaned = super().clean()
        if cleaned.get('password') and cleaned.get('password_repeat') \
                and cleaned['password'] != cleaned['password_repeat']:
            self.add_error('password_repeat', 'Пароли не совпадают')
        return cleaned


class LoginForm(forms.Form):
    login = forms.CharField(label='Логин')
    password = forms.CharField(label='Пароль', widget=forms.PasswordInput)
