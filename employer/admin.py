from django.contrib import admin

from .models import BulletinPaie, Ticket


@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = ["objet", "employe", "type_ticket", "statut", "date_depot"]
    list_filter = ["type_ticket", "statut"]
    search_fields = ["objet", "employe__matricule", "employe__nom_complet"]


@admin.register(BulletinPaie)
class BulletinPaieAdmin(admin.ModelAdmin):
    list_display = ["employe", "mois", "annee", "salaire_brut", "deductions"]
    list_filter = ["annee", "mois"]
