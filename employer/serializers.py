from rest_framework import serializers

from .models import BulletinPaie, Ticket


class TicketSerializer(serializers.ModelSerializer):
    """Lecture d'un ticket cote employe."""

    type_libelle = serializers.CharField(source="get_type_ticket_display", read_only=True)
    statut_libelle = serializers.CharField(source="get_statut_display", read_only=True)

    class Meta:
        model = Ticket
        fields = [
            "id", "type_ticket", "type_libelle", "objet", "categorie", "description",
            "statut", "statut_libelle", "reponse", "date_depot", "date_traitement",
        ]
        read_only_fields = ["statut", "reponse", "date_depot", "date_traitement"]


class TicketCreationSerializer(serializers.ModelSerializer):
    """Ecran 03 - Creation d'un ticket."""

    class Meta:
        model = Ticket
        fields = ["id", "type_ticket", "objet", "categorie", "description"]

    def create(self, donnees):
        donnees["employe"] = self.context["request"].user
        return super().create(donnees)


class BulletinPaieSerializer(serializers.ModelSerializer):
    net_a_payer = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)

    class Meta:
        model = BulletinPaie
        fields = [
            "id", "employe", "annee", "mois", "salaire_brut", "primes",
            "deductions", "net_a_payer", "date_generation",
        ]
        read_only_fields = ["employe", "date_generation"]
