from django import forms
from django.core.exceptions import ValidationError

from .models import User, Request


class RegistrationForm(forms.ModelForm):
    password = forms.CharField(label='Пароль', widget=forms.PasswordInput)
    password2 = forms.CharField(label='Повторите пароль', widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ['username', 'full_name']

    def clean_password2(self):
        cd = self.cleaned_data
        if cd.get('password') != cd.get('password2'):
            raise ValidationError('Пароли не совпадают.')
        return cd.get('password')

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password'])
        if commit:
            user.save()
        return user


class LoginForm(forms.Form):
    username = forms.CharField(label='Логин')
    password = forms.CharField(label='Пароль', widget=forms.PasswordInput)


class RequestForm(forms.ModelForm):
    class Meta:
        model = Request
        fields = ['title', 'category', 'description', 'photo']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
        }

    def clean_photo(self):
        photo = self.cleaned_data.get('photo')
        if photo and photo.size > 2 * 1024 * 1024:
            raise ValidationError('Размер фото не должен превышать 2 МБ.')
        return photo

class RequestForm(forms.ModelForm):
    class Meta:
        model = Request
        fields = ['title', 'category', 'description', 'photo']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
        }

    def clean_photo(self):
        photo = self.cleaned_data.get('photo')
        if photo:
            if photo.size > 2 * 1024 * 1024:
                raise ValidationError('Размер фото не должен превышать 2 МБ.')
            ext = photo.name.rsplit('.', 1)[-1].lower()
            if ext not in ('jpg', 'jpeg', 'png', 'bmp'):
                raise ValidationError('Допустимые форматы: jpg, jpeg, png, bmp.')
        return photo

from .models import User, Request, Category


class StatusInProgressForm(forms.ModelForm):
    class Meta:
        model = Request
        fields = ['admin_comment']
        labels = {'admin_comment': 'Комментарий'}


class StatusDoneForm(forms.ModelForm):
    class Meta:
        model = Request
        fields = ['design_image']
        labels = {'design_image': 'Изображение дизайна'}

    def clean_design_image(self):
        design = self.cleaned_data.get('design_image')
        if design:
            if design.size > 2 * 1024 * 1024:
                raise ValidationError('Размер изображения не должен превышать 2 МБ.')
            ext = design.name.rsplit('.', 1)[-1].lower()
            if ext not in ('jpg', 'jpeg', 'png', 'bmp'):
                raise ValidationError('Допустимые форматы: jpg, jpeg, png, bmp.')
        return design


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name']
        labels = {'name': 'Название категории'}
