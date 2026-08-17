from django.contrib.auth import authenticate
from rest_framework import serializers

from .models import Departement, Employe, Role


class RoleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Role
        fields = ["id", "code", "libelle", "description"]


class DepartementSerializer(serializers.ModelSerializer):
    nombre_employes = serializers.IntegerField(source="employes.count", read_only=True)

    class Meta:
        model = Departement
        fields = ["id", "code", "nom", "description", "nombre_employes"]


class EmployeSerializer(serializers.ModelSerializer):
    """Fiche employe en lecture (profil, listes)."""

    departement_nom = serializers.CharField(source="departement.nom", read_only=True)
    role_code = serializers.CharField(source="role.code", read_only=True)

    class Meta:
        model = Employe
        fields = [
            "id", "matricule", "nom_complet", "email", "telephone", "date_naissance",
            "poste", "departement", "departement_nom", "role", "role_code",
            "type_contrat", "date_embauche", "salaire_base", "statut",
        ]
        read_only_fields = ["matricule", "role", "salaire_base", "statut"]


class ConnexionSerializer(serializers.Serializer):
    """Ecran 01 - Connexion : matricule + mot de passe."""

    matricule = serializers.CharField()
    mot_de_passe = serializers.CharField(write_only=True, style={"input_type": "password"})

    def validate(self, data):
        employe = authenticate(
            request=self.context.get("request"),
            username=data["matricule"],
            password=data["mot_de_passe"],
        )
        if employe is None:
            raise serializers.ValidationError("Matricule ou mot de passe incorrect.")
        if not employe.is_active:
            raise serializers.ValidationError("Ce compte est desactive.")
        data["employe"] = employe
        return data


class ChangementMotDePasseSerializer(serializers.Serializer):
    ancien_mot_de_passe = serializers.CharField(write_only=True)
    nouveau_mot_de_passe = serializers.CharField(write_only=True, min_length=8)

    def validate_ancien_mot_de_passe(self, valeur):
        if not self.context["request"].user.check_password(valeur):
            raise serializers.ValidationError("Ancien mot de passe incorrect.")
        return valeur
