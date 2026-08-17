from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import Departement, Employe, Role


@admin.register(Employe)
class EmployeAdmin(UserAdmin):
    ordering = ["matricule"]
    list_display = ["matricule", "nom_complet", "departement", "role", "statut"]
    list_filter = ["departement", "role", "type_contrat", "statut"]
    search_fields = ["matricule", "nom_complet", "email"]
    fieldsets = (
        (None, {"fields": ("matricule", "password")}),
        ("Identite", {"fields": ("nom_complet", "email", "telephone", "date_naissance")}),
        ("Poste", {"fields": ("poste", "departement", "role", "type_contrat",
                              "date_embauche", "salaire_base", "statut")}),
        ("Permissions", {"fields": ("is_active", "is_staff", "is_superuser")}),
    )
    add_fieldsets = (
        (None, {
            "classes": ("wide",),
            "fields": ("matricule", "nom_complet", "password1", "password2"),
        }),
    )


admin.site.register(Role)
admin.site.register(Departement)
