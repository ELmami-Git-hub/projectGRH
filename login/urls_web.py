from django.urls import path

from .views_web import page_connexion, page_deconnexion

app_name = "login-web"

urlpatterns = [
    path("", page_connexion, name="connexion"),
    path("deconnexion/", page_deconnexion, name="deconnexion"),
]
