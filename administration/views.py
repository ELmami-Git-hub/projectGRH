from django.db.models import Q
from django.utils import timezone
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from employer.models import BulletinPaie, Ticket
from login.models import Departement, Employe, Role
from login.permissions import EstAdmin
from login.serializers import DepartementSerializer, RoleSerializer

from .serializers import (
    BulletinAdminSerializer,
    EmployeAdminSerializer,
    TicketAdminSerializer,
    TraitementTicketSerializer,
)


class EmployeViewSet(viewsets.ModelViewSet):
    """Gestion des employes : liste (?recherche=&departement=), ajout, modification."""

    serializer_class = EmployeAdminSerializer
    permission_classes = [EstAdmin]

    def get_queryset(self):
        queryset = Employe.objects.select_related("departement", "role")
        recherche = self.request.query_params.get("recherche")
        departement = self.request.query_params.get("departement")
        if recherche:
            queryset = queryset.filter(
                Q(matricule__icontains=recherche) | Q(nom_complet__icontains=recherche)
            )
        if departement:
            queryset = queryset.filter(departement_id=departement)
        return queryset

    @action(detail=True, methods=["post"])
    def role(self, request, pk=None):
        """POST /api/admin/employes/<id>/role/  {"role": <id>} - colonne Role du tableau."""
        employe = self.get_object()
        employe.role = Role.objects.get(pk=request.data.get("role"))
        employe.save(update_fields=["role"])
        return Response(self.get_serializer(employe).data)


class DepartementViewSet(viewsets.ModelViewSet):
    queryset = Departement.objects.all()
    serializer_class = DepartementSerializer
    permission_classes = [EstAdmin]


class RoleViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Role.objects.all()
    serializer_class = RoleSerializer
    permission_classes = [EstAdmin]


class TicketAdminViewSet(viewsets.ReadOnlyModelViewSet):
    """Liste de tous les tickets + action de traitement."""

    serializer_class = TicketAdminSerializer
    permission_classes = [EstAdmin]

    def get_queryset(self):
        queryset = Ticket.objects.select_related("employe", "employe__departement")
        recherche = self.request.query_params.get("recherche")
        statut = self.request.query_params.get("statut")
        if recherche:
            queryset = queryset.filter(
                Q(objet__icontains=recherche)
                | Q(employe__nom_complet__icontains=recherche)
                | Q(employe__matricule__icontains=recherche)
            )
        if statut:
            queryset = queryset.filter(statut=statut)
        return queryset

    @action(detail=True, methods=["post"])
    def traiter(self, request, pk=None):
        """POST /api/admin/tickets/<id>/traiter/  {"statut": "TRAITE", "reponse": "..."}"""
        ticket = self.get_object()
        serializer = TraitementTicketSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        ticket.statut = serializer.validated_data["statut"]
        ticket.reponse = serializer.validated_data.get("reponse", "")
        ticket.date_traitement = timezone.now()
        ticket.traite_par = request.user
        ticket.save()
        return Response(TicketAdminSerializer(ticket).data)


class BulletinViewSet(viewsets.ModelViewSet):
    """Generation et suivi des bulletins de paie de tous les employes."""

    queryset = BulletinPaie.objects.select_related("employe")
    serializer_class = BulletinAdminSerializer
    permission_classes = [EstAdmin]
