from django.apps import AppConfig


class AdministrationConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "administration"
    # Le label ne peut pas etre "admin" : django.contrib.admin occupe deja ce label.
    label = "administration"
    verbose_name = "Espace administrateur"
