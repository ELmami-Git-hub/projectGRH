from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers

from employer.models import BulletinPaie, Ticket
from login.models import Employe


class EmployeAdminSerializer(serializers.ModelSerializer):
    """Formulaire admin < Ajouter / modifier un employe >."""

    mot_de_passe = serializers.CharField(
        write_only=True, required=False, validators=[validate_password]
    )
    departement_nom = serializers.CharField(source="departement.nom", read_only=True)
    role_code = serializers.CharField(source="role.code", read_only=True)

    class Meta:
        model = Employe
        fields = [
            "id", "matricule", "nom_complet", "email", "telephone", "date_naissance",
            "poste", "departement", "departement_nom", "role", "role_code",
            "type_contrat", "date_embauche", "salaire_base", "statut", "is_active",
            "mot_de_passe",
        ]

    def create(self, donnees):
        mot_de_passe = donnees.pop("mot_de_passe", None) or donnees["matricule"]
        return Employe.objects.create_user(password=mot_de_passe, **donnees)

    def update(self, instance, donnees):
        mot_de_passe = donnees.pop("mot_de_passe", None)
        employe = super().update(instance, donnees)
        if mot_de_passe:
            employe.set_password(mot_de_passe)
            employe.save()
        return employe


class TicketAdminSerializer(serializers.ModelSerializer):
    """Liste des tickets cote admin : on affiche aussi le demandeur."""

    matricule = serializers.CharField(source="employe.matricule", read_only=True)
    nom_employe = serializers.CharField(source="employe.nom_complet", read_only=True)
    departement = serializers.CharField(source="employe.departement.nom", read_only=True)
    type_libelle = serializers.CharField(source="get_type_ticket_display", read_only=True)
    statut_libelle = serializers.CharField(source="get_statut_display", read_only=True)

    class Meta:
        model = Ticket
        fields = [
            "id", "employe", "matricule", "nom_employe", "departement",
            "type_ticket", "type_libelle", "objet", "categorie", "description",
            "statut", "statut_libelle", "reponse", "date_depot", "date_traitement",
        ]


class TraitementTicketSerializer(serializers.Serializer):
    """Ecran < Traiter un ticket > : boutons Enregistrer / Refuser."""

    statut = serializers.ChoiceField(choices=[Ticket.TRAITE, Ticket.REFUSE])
    reponse = serializers.CharField(allow_blank=True, required=False)


class BulletinAdminSerializer(serializers.ModelSerializer):
    """Generation d'un bulletin par l'administrateur (employe choisi explicitement)."""

    employe = serializers.PrimaryKeyRelatedField(queryset=Employe.objects.all())
    matricule = serializers.CharField(source="employe.matricule", read_only=True)
    nom_employe = serializers.CharField(source="employe.nom_complet", read_only=True)
    net_a_payer = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)

    class Meta:
        model = BulletinPaie
        fields = [
            "id", "employe", "matricule", "nom_employe", "annee", "mois",
            "salaire_brut", "primes", "deductions", "net_a_payer", "date_generation",
        ]
