from django.urls import path

from . import views

app_name = "core"

urlpatterns = [
    path("", views.landing, name="landing"),
    path("caracteristicas/", views.caracteristicas, name="caracteristicas"),
    path("demo/", views.demo, name="demo"),
    path("sobre-nosotros/", views.sobre_nosotros, name="sobre_nosotros"),
    path("legales/", views.aviso_legal, name="aviso_legal"),
    path("legales/privacidad/", views.privacidad, name="privacidad"),
    path("legales/cookies/", views.cookies, name="cookies"),
]
