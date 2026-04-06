from django import forms

from .models import Contacto


class ContactoForm(forms.ModelForm):
    rgpd_aceptado = forms.BooleanField(
        required=True,
        label="He leído y acepto la política de privacidad",
        error_messages={
            "required": "Debes aceptar la política de privacidad para enviar el mensaje.",
        },
    )

    class Meta:
        model = Contacto
        fields = ["nombre", "email", "telefono", "mensaje", "rgpd_aceptado"]
        widgets = {
            "nombre": forms.TextInput(attrs={"placeholder": "Tu nombre completo"}),
            "email": forms.EmailInput(attrs={"placeholder": "tu@email.com"}),
            "telefono": forms.TextInput(attrs={"placeholder": "+34 600 000 000"}),
            "mensaje": forms.Textarea(
                attrs={"placeholder": "Escribe tu mensaje...", "rows": 5}
            ),
        }
