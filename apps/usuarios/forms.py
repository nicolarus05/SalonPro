from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.utils import timezone

from .models import CustomUser


class RegistroForm(UserCreationForm):
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={"placeholder": "tu@email.com"}),
    )
    first_name = forms.CharField(
        max_length=150,
        required=True,
        label="Nombre",
        widget=forms.TextInput(attrs={"placeholder": "Tu nombre"}),
    )
    last_name = forms.CharField(
        max_length=150,
        required=True,
        label="Apellidos",
        widget=forms.TextInput(attrs={"placeholder": "Tus apellidos"}),
    )
    rgpd_aceptado = forms.BooleanField(
        required=True,
        label="He leído y acepto la política de privacidad",
        error_messages={
            "required": "Debes aceptar la política de privacidad para registrarte.",
        },
    )

    class Meta:
        model = CustomUser
        fields = [
            "username",
            "email",
            "first_name",
            "last_name",
            "password1",
            "password2",
            "rgpd_aceptado",
        ]
        widgets = {
            "username": forms.TextInput(attrs={"placeholder": "Nombre de usuario"}),
        }

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data["email"]
        if self.cleaned_data.get("rgpd_aceptado"):
            user.rgpd_aceptado = True
            user.rgpd_fecha_aceptacion = timezone.now()
        if commit:
            user.save()
        return user


class PerfilForm(forms.ModelForm):
    class Meta:
        model = CustomUser
        fields = ["first_name", "last_name", "email"]
        labels = {
            "first_name": "Nombre",
            "last_name": "Apellidos",
            "email": "Correo electrónico",
        }
