from django import forms

from .models import Suscriptor


class NewsletterForm(forms.ModelForm):
    rgpd_aceptado = forms.BooleanField(
        required=True,
        label="Acepto recibir comunicaciones y la política de privacidad",
        error_messages={
            "required": "Debes aceptar la política de privacidad.",
        },
    )

    class Meta:
        model = Suscriptor
        fields = ["email", "nombre", "rgpd_aceptado"]
        widgets = {
            "email": forms.EmailInput(attrs={"placeholder": "tu@email.com"}),
            "nombre": forms.TextInput(attrs={"placeholder": "Tu nombre (opcional)"}),
        }
