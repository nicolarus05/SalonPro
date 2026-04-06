"""
Servicio de envío de emails transaccionales vía Brevo (SMTP de Django).
"""

from django.conf import settings
from django.core.mail import send_mail


def notificar_nuevo_contacto(contacto):
    """
    Envía un email al administrador cuando se recibe un nuevo mensaje de contacto.
    """
    asunto = f"[SalonFlow] Nuevo mensaje de contacto: {contacto.nombre}"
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

    send_mail(
        subject=asunto,
        message=cuerpo,
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[settings.EMAIL_ADMIN],
        fail_silently=True,
    )


def notificar_nuevo_registro(user):
    """
    Envía un email al administrador cuando un nuevo usuario se registra.
    """
    asunto = f"[SalonFlow] Nuevo registro: {user.email}"
    cuerpo = (
        f"Se ha registrado un nuevo usuario.\n\n"
        f"Usuario: {user.username}\n"
        f"Nombre: {user.get_full_name()}\n"
        f"Email: {user.email}\n"
        f"Fecha: {user.date_joined.strftime('%d/%m/%Y %H:%M')}\n"
    )

    send_mail(
        subject=asunto,
        message=cuerpo,
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[settings.EMAIL_ADMIN],
        fail_silently=True,
    )
