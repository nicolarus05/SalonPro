from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.shortcuts import redirect, render
from django.utils.http import url_has_allowed_host_and_scheme

from apps.core.email_service import notificar_nuevo_registro
from apps.core.turnstile import verificar_turnstile

from .forms import PerfilForm, RegistroForm


def registro(request):
    """Registro de nuevo usuario (lead caliente)."""
    if request.user.is_authenticated:
        return redirect("usuarios:perfil")

    if request.method == "POST":
        form = RegistroForm(request.POST)

        if not verificar_turnstile(request):
            messages.error(request, "Verificación antispam fallida. Inténtalo de nuevo.")
            return render(request, "usuarios/registro.html", {"form": form})

        if form.is_valid():
            user = form.save()
            notificar_nuevo_registro(user)
            login(request, user)
            messages.success(request, "¡Bienvenido a Salon Hair Studio! Tu cuenta ha sido creada.")
            return redirect("usuarios:perfil")
    else:
        form = RegistroForm()

    return render(request, "usuarios/registro.html", {"form": form})


def login_view(request):
    """Inicio de sesión."""
    if request.user.is_authenticated:
        return redirect("usuarios:perfil")

    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            next_url = request.GET.get("next", "")
            if not url_has_allowed_host_and_scheme(
                next_url, allowed_hosts={request.get_host()}
            ):
                next_url = "usuarios:perfil"
            return redirect(next_url)
        else:
            messages.error(request, "Usuario o contraseña incorrectos.")
    else:
        form = AuthenticationForm()

    return render(request, "usuarios/login.html", {"form": form})


def logout_view(request):
    """Cierre de sesión."""
    logout(request)
    messages.info(request, "Has cerrado sesión correctamente.")
    return redirect("/")


@login_required
def perfil(request):
    """Área privada ligera — edición de datos personales."""
    if request.method == "POST":
        form = PerfilForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, "Datos actualizados correctamente.")
            return redirect("usuarios:perfil")
    else:
        form = PerfilForm(instance=request.user)

    return render(request, "usuarios/perfil.html", {"form": form})
