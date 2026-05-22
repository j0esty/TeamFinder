from django import forms
from django.contrib.auth import authenticate
from .models import User

# Форма для регистрации нового юзера
class UserRegistrationForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput, label="Пароль")
    
    class Meta:
        model = User
        fields = ['name', 'surname', 'email', 'password']

    def save(self, commit=True):
        # Переопределяем сохранение, чтобы пароль хешировался, а не лежал открытым текстом
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password'])
        if commit:
            user.save()
        return user

# Форма для входа на сайт
class UserLoginForm(forms.Form):
    email = forms.EmailField(label="Электронная почта")
    password = forms.CharField(widget=forms.PasswordInput, label="Пароль")

    def clean(self):
        cleaned_data = super().clean()
        email = cleaned_data.get('email')
        password = cleaned_data.get('password')

        if email and password:
            user = authenticate(email=email, password=password)
            if not user:
                raise forms.ValidationError("Неверный имейл или пароль. Попробуйте еще раз.")
        return cleaned_data