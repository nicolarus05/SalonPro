import re
from django.core.exceptions import ValidationError


class UppercaseValidator:
    """Exige al menos una letra mayúscula en la contraseña."""

    def validate(self, password, user=None):
        if not re.search(r"[A-Z]", password):
            raise ValidationError(
                "La contraseña debe contener al menos una letra mayúscula.",
                code="password_no_uppercase",
            )

    def get_help_text(self):
        return "Tu contraseña debe contener al menos una letra mayúscula."
