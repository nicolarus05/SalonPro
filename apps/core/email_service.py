"""
Servicio de envío de emails transaccionales vía Brevo (SMTP de Django).
"""

import logging

from django.conf import settings
from django.core.mail import send_mail

logger = logging.getLogger(__name__)


def notificar_nuevo_contacto(contacto):
    """
    Envía un email al administrador cuando se recibe un nuevo mensaje de contacto.
    """
    asunto = f"[Salon Hair Studio] Nuevo mensaje de contacto: {contacto.nombre}"
    cuerpo = (
        f"Has recibido un nuevo mensaje de contacto.\n\n"
        f"Nombre: {contacto.nombre}\n"
        f"Email: {contacto.email}\n"
        f"Teléfono: {contacto.telefono or 'No proporcionado'}\n"
        f"Mensaje:\n{contacto.mensaje}\n\n"
        f"Fecha: {contacto.creado_en.strftime('%d/%m/%Y %H:%M')}\n"
        f"---\n"
        f"Puedes gestionar este contacto desde el panel de administración."
    )

    try:
        send_mail(
            subject=asunto,
            message=cuerpo,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[settings.EMAIL_ADMIN],
        )
    except Exception:
        logger.exception("Error enviando email de contacto: %s", contacto.email)


def notificar_nuevo_registro(user):
    """
    Envía un email al administrador cuando un nuevo usuario se registra.
    """
    asunto = f"[Salon Hair Studio] Nuevo registro: {user.email}"
    cuerpo = (
        f"Se ha registrado un nuevo usuario.\n\n"
        f"Usuario: {user.username}\n"
        f"Nombre: {user.get_full_name()}\n"
        f"Email: {user.email}\n"
        f"Fecha: {user.date_joined.strftime('%d/%m/%Y %H:%M')}\n"
    )

    try:
        send_mail(
            subject=asunto,
            message=cuerpo,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[settings.EMAIL_ADMIN],
        )
    except Exception:
        logger.exception("Error enviando email de registro: %s", user.email)
