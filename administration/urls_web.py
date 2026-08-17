from django.urls import path

from .views_web import (
    ajouter_employe,
    creer_ticket,
    changer_role,
    employes,
    profil,
    tickets,
    traiter_ticket,
)

app_name = "administration-web"

urlpatterns = [
    path("tickets/", tickets, name="tickets"),
    path("tickets/nouveau/", creer_ticket, name="creer-ticket"),
    path("tickets/<int:ticket_id>/traiter/", traiter_ticket, name="traiter-ticket"),
    path("employes/", employes, name="employes"),
    path("employes/nouveau/", ajouter_employe, name="ajouter-employe"),
    path("employes/<int:employe_id>/role/", changer_role, name="changer-role"),
    path("profil/", profil, name="profil"),
]
