"""Vues HTML de l'espace employé (écrans 02 à 05 des maquettes)."""

from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from .models import BulletinPaie, Ticket

MOIS = [
    "", "Janvier", "Février", "Mars", "Avril", "Mai", "Juin",
    "Juillet", "Août", "Septembre", "Octobre", "Novembre", "Décembre",
]


@login_required
def mes_tickets(request):
    """Ecran 02 — historique des réclamations et demandes."""
    return render(request, "employer/mes_tickets.html", {
        "page": "tickets",
        "tickets": Ticket.objects.filter(employe=request.user),
    })


@login_required
def creer_ticket(request):
    """Ecran 03 — formulaire de dépôt."""
    valeurs, erreurs = {}, {}
    if request.method == "POST":
        valeurs = {
            "type_ticket": request.POST.get("type_ticket", Ticket.DEMANDE),
            "objet": request.POST.get("objet", "").strip(),
            "categorie": request.POST.get("categorie", "").strip(),
            "description": request.POST.get("description", "").strip(),
        }
        if not valeurs["objet"]:
            erreurs["objet"] = "Indiquez l'objet du ticket."
        if not valeurs["description"]:
            erreurs["description"] = "Décrivez votre demande."
        if not erreurs:
            Ticket.objects.create(employe=request.user, **valeurs)
            return redirect("employer-web:mes-tickets")

    return render(request, "employer/ticket_form.html", {
        "page": "tickets", "valeurs": valeurs, "erreurs": erreurs,
    })


@login_required
def bulletin(request):
    """Ecran 04 — bulletin du mois sélectionné."""
    bulletins = list(BulletinPaie.objects.filter(employe=request.user))
    for element in bulletins:
        element.libelle_mois = MOIS[element.mois]

    choisi = None
    if bulletins:
        identifiant = request.GET.get("bulletin")
        choisi = next((b for b in bulletins if str(b.id) == identifiant), bulletins[0])

    return render(request, "employer/bulletin.html", {
        "page": "bulletin", "bulletins": bulletins, "bulletin": choisi,
    })


@login_required
def profil(request):
    """Ecran 05 — fiche personnelle."""
    return render(request, "employer/profil.html", {"page": "profil", "employe": request.user})
