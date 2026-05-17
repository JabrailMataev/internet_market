from django import forms
from django.contrib.auth.models import User
from .models import Product


class RegisterForm(forms.Form):
    '''
    Форма для регистрации с проверкой правильно ли пользователь ввел пароль повторно так же проверяем почту и имя есть ли они в БД
    '''
    username = forms.CharField(max_length=100, label='Имя')
    email = forms.EmailField(max_length=30, label='Почта')
    password = forms.CharField(
    widget=forms.PasswordInput(attrs = {
        'placeholder': 'Введите пароль'
        }),
    label='Пароль',
    min_length= 8,
    error_messages={'min_length':'Пароль должен содержать не менее 8 символов!'}
    )

    confirm_password = forms.CharField(
    widget=forms.PasswordInput(attrs = {
        'placeholder': 'Введите пароль'
        }),
    label='Подтвердите пароль',
    )
    def clean_name(self):
        cleaned_data = super().clean()
        username = cleaned_data.get('username')

        if User.objects.filter(username=username).exists():
            raise forms.ValidationError('Такое имя уже занято!')
        return username

    def clean_email(self):
        cleaned_data = super().clean()
        email = cleaned_data.get('email')

        if User.objects.filter(email=email).exists():
            raise forms.ValidationError('Такая почта уже используется!')
        return email

    def clean_confirm_password(self):
        cleaned_data = super().clean()
        password = cleaned_data.get('password')
        confirm = cleaned_data.get('confirm_password')

        if password and confirm and password != confirm:
            self.add_error('confirm_password', 'Пароли не совпадают!')


class LoginForm(forms.Form):
    '''Форма для входа если аккаунт существует'''
    name = forms.CharField(max_length=100, label='Имя')
    password = forms.CharField(min_length=8, widget=forms.PasswordInput(attrs={
        'placeholder': 'Введите пароль'
    }),
    label='Пароль'
    )