from django.urls import path

from .views import (
    ChangementMotDePasseAPIView,
    ConnexionAPIView,
    DeconnexionAPIView,
    MoiAPIView,
)

app_name = "login"

urlpatterns = [
    path("connexion/", ConnexionAPIView.as_view(), name="connexion"),
    path("deconnexion/", DeconnexionAPIView.as_view(), name="deconnexion"),
    path("moi/", MoiAPIView.as_view(), name="moi"),
    path("mot-de-passe/", ChangementMotDePasseAPIView.as_view(), name="mot-de-passe"),
]
