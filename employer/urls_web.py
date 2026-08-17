from django.urls import path

from .views_web import bulletin, creer_ticket, mes_tickets, profil

app_name = "employer-web"

urlpatterns = [
    path("tickets/", mes_tickets, name="mes-tickets"),
    path("tickets/nouveau/", creer_ticket, name="creer-ticket"),
    path("bulletin/", bulletin, name="bulletin"),
    path("profil/", profil, name="profil"),
]
