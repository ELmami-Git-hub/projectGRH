from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin
from django.db import models

from .managers import EmployeManager


class Role(models.Model):
    """Role fonctionnel de l'utilisateur (demande du professeur : pas d'heritage)."""

    ADMIN = "ADMIN"
    EMPLOYE = "EMPLOYE"
    CHOIX_CODE = [(EMPLOYE, "Employe"), (ADMIN, "Administrateur")]

    code = models.CharField(max_length=20, choices=CHOIX_CODE, unique=True)
    libelle = models.CharField(max_length=60)
    description = models.TextField(blank=True)

    class Meta:
        verbose_name = "Role"
        verbose_name_plural = "Roles"

    def __str__(self):
        return self.libelle


class Departement(models.Model):
    code = models.CharField(max_length=10, unique=True)
    nom = models.CharField(max_length=100)
    description = models.TextField(blank=True)

    class Meta:
        verbose_name = "Departement"
        ordering = ["nom"]

    def __str__(self):
        return self.nom


class Employe(AbstractBaseUser, PermissionsMixin):
    """Compte utilisateur = fiche employe. Connexion par matricule + mot de passe."""

    CDI, CDD, STAGE = "CDI", "CDD", "STAGE"
    CHOIX_CONTRAT = [(CDI, "CDI"), (CDD, "CDD"), (STAGE, "Stage")]

    ACTIF, INACTIF = "ACTIF", "INACTIF"
    CHOIX_STATUT = [(ACTIF, "Actif"), (INACTIF, "Inactif")]

    matricule = models.CharField(max_length=20, unique=True)
    nom_complet = models.CharField(max_length=120)
    email = models.EmailField(blank=True)
    telephone = models.CharField(max_length=30, blank=True)
    date_naissance = models.DateField(null=True, blank=True)

    poste = models.CharField(max_length=100, blank=True)
    departement = models.ForeignKey(
        Departement, on_delete=models.SET_NULL, null=True, blank=True,
        related_name="employes",
    )
    role = models.ForeignKey(
        Role, on_delete=models.SET_NULL, null=True, blank=True, related_name="employes"
    )
    type_contrat = models.CharField(max_length=10, choices=CHOIX_CONTRAT, default=CDI)
    date_embauche = models.DateField(null=True, blank=True)
    salaire_base = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    statut = models.CharField(max_length=10, choices=CHOIX_STATUT, default=ACTIF)

    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    date_creation = models.DateTimeField(auto_now_add=True)

    objects = EmployeManager()

    USERNAME_FIELD = "matricule"
    REQUIRED_FIELDS = ["nom_complet"]

    class Meta:
        verbose_name = "Employe"
        ordering = ["matricule"]

    def __str__(self):
        return f"{self.matricule} - {self.nom_complet}"

    @property
    def est_admin(self):
        return self.is_superuser or (self.role is not None and self.role.code == Role.ADMIN)
