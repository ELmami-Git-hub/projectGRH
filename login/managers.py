from django.contrib.auth.models import BaseUserManager


class EmployeManager(BaseUserManager):
    """Gestionnaire de comptes : la cle de connexion est le matricule."""

    use_in_migrations = True

    def create_user(self, matricule, nom_complet="", password=None, **extra):
        if not matricule:
            raise ValueError("Le matricule est obligatoire.")
        email = extra.pop("email", "")
        employe = self.model(
            matricule=matricule,
            nom_complet=nom_complet,
            email=self.normalize_email(email) if email else "",
            **extra,
        )
        employe.set_password(password)
        employe.save(using=self._db)
        return employe

    def create_superuser(self, matricule, nom_complet="", password=None, **extra):
        extra.setdefault("is_staff", True)
        extra.setdefault("is_superuser", True)
        extra.setdefault("is_active", True)
        if extra.get("is_staff") is not True:
            raise ValueError("Un superutilisateur doit avoir is_staff=True.")
        if extra.get("is_superuser") is not True:
            raise ValueError("Un superutilisateur doit avoir is_superuser=True.")
        return self.create_user(matricule, nom_complet, password, **extra)
