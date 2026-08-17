"""Jeu de donnees minimal pour tester l'API : python manage.py init_grh"""

from django.core.management.base import BaseCommand

from login.models import Departement, Employe, Role


class Command(BaseCommand):
    help = "Cree les roles, un departement, un administrateur et un employe de test."

    def handle(self, *args, **options):
        role_admin, _ = Role.objects.get_or_create(
            code=Role.ADMIN, defaults={"libelle": "Administrateur"}
        )
        role_employe, _ = Role.objects.get_or_create(
            code=Role.EMPLOYE, defaults={"libelle": "Employe"}
        )
        departement, _ = Departement.objects.get_or_create(
            code="INFO", defaults={"nom": "Informatique"}
        )

        if not Employe.objects.filter(matricule="25001").exists():
            Employe.objects.create_user(
                matricule="25001", nom_complet="Admin GRH", password="admin1234",
                role=role_admin, departement=departement, is_staff=True,
            )
        if not Employe.objects.filter(matricule="25223").exists():
            Employe.objects.create_user(
                matricule="25223", nom_complet="Employe Test", password="employe1234",
                role=role_employe, departement=departement, poste="Developpeur",
            )
        self.stdout.write(self.style.SUCCESS(
            "Donnees pretes : admin 25001/admin1234, employe 25223/employe1234"
        ))
