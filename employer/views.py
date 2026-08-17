from rest_framework import mixins, viewsets

from login.permissions import EstEmploye

from .models import BulletinPaie, Ticket
from .serializers import BulletinPaieSerializer, TicketCreationSerializer, TicketSerializer


class MesTicketsViewSet(
    mixins.ListModelMixin,
    mixins.CreateModelMixin,
    mixins.RetrieveModelMixin,
    viewsets.GenericViewSet,
):
    """Ecrans 02 et 03 : historique et depot des tickets de l'employe connecte."""

    permission_classes = [EstEmploye]

    def get_queryset(self):
        queryset = Ticket.objects.filter(employe=self.request.user)
        statut = self.request.query_params.get("statut")
        type_ticket = self.request.query_params.get("type")
        if statut:
            queryset = queryset.filter(statut=statut)
        if type_ticket:
            queryset = queryset.filter(type_ticket=type_ticket)
        return queryset

    def get_serializer_class(self):
        return TicketCreationSerializer if self.action == "create" else TicketSerializer


class MesBulletinsViewSet(viewsets.ReadOnlyModelViewSet):
    """Ecran 04 : bulletins de paie de l'employe connecte (filtre ?annee=&mois=)."""

    serializer_class = BulletinPaieSerializer
    permission_classes = [EstEmploye]

    def get_queryset(self):
        queryset = BulletinPaie.objects.filter(employe=self.request.user)
        annee = self.request.query_params.get("annee")
        mois = self.request.query_params.get("mois")
        if annee:
            queryset = queryset.filter(annee=annee)
        if mois:
            queryset = queryset.filter(mois=mois)
        return queryset
