from django.conf import settings
from django.db import models


class Ticket(models.Model):
    """Reclamation ou demande deposee par un employe (rubrique unique)."""

    RECLAMATION, DEMANDE = "RECLAMATION", "DEMANDE"
    CHOIX_TYPE = [(RECLAMATION, "Reclamation"), (DEMANDE, "Demande")]

    EN_ATTENTE, EN_COURS, TRAITE, REFUSE = "EN_ATTENTE", "EN_COURS", "TRAITE", "REFUSE"
    CHOIX_STATUT = [
        (EN_ATTENTE, "Nouveau"),
        (EN_COURS, "En cours"),
        (TRAITE, "Traite"),
        (REFUSE, "Refuse"),
    ]

    COULEURS_STATUT = {
        EN_ATTENTE: "badge-orange",
        EN_COURS: "badge-bleu",
        TRAITE: "badge-vert",
        REFUSE: "badge-rouge",
    }

    employe = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="tickets"
    )
    type_ticket = models.CharField(max_length=15, choices=CHOIX_TYPE, default=DEMANDE)
    objet = models.CharField(max_length=150)
    categorie = models.CharField(max_length=60, blank=True)
    description = models.TextField()

    statut = models.CharField(max_length=15, choices=CHOIX_STATUT, default=EN_ATTENTE)
    reponse = models.TextField(blank=True)
    date_depot = models.DateTimeField(auto_now_add=True)
    date_traitement = models.DateTimeField(null=True, blank=True)
    traite_par = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True,
        related_name="tickets_traites",
    )

    class Meta:
        ordering = ["-date_depot"]

    def __str__(self):
        return f"{self.get_type_ticket_display()} - {self.objet}"

    @property
    def classe_badge(self):
        """Classe CSS du badge de statut, utilisee par les gabarits."""
        return self.COULEURS_STATUT.get(self.statut, "badge-gris")

    @property
    def numero(self):
        """Numero affiche dans l'interface, ex. 2026-042."""
        return f"{self.date_depot.year}-{self.id:03d}"


class BulletinPaie(models.Model):
    """Bulletin mensuel consultable par l'employe, genere par l'administrateur."""

    employe = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="bulletins"
    )
    annee = models.PositiveIntegerField()
    mois = models.PositiveSmallIntegerField()  # 1 a 12

    salaire_brut = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    primes = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    deductions = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    date_generation = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-annee", "-mois"]
        unique_together = ("employe", "annee", "mois")
        verbose_name = "Bulletin de paie"
        verbose_name_plural = "Bulletins de paie"

    @property
    def net_a_payer(self):
        return self.salaire_brut + self.primes - self.deductions

    def __str__(self):
        return f"Bulletin {self.mois:02d}/{self.annee} - {self.employe.matricule}"
