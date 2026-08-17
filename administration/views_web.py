"""Vues HTML de l'espace administrateur (écrans A1 à A4 des maquettes)."""

from functools import wraps

from django.contrib.auth.decorators import login_required
from django.db import IntegrityError
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from employer.models import Ticket
from login.models import Departement, Employe, Role


def admin_requis(vue):
    """Réserve la page aux comptes dont le rôle est ADMIN.

    Un employé déjà connecté est renvoyé vers son espace plutôt que vers
    la page de connexion : cela évite une boucle de redirection.
    """

    @wraps(vue)
    @login_required
    def enveloppe(request, *args, **kwargs):
        if not request.user.est_admin:
            return redirect("employer-web:mes-tickets")
        return vue(request, *args, **kwargs)

    return enveloppe


@admin_requis
def tickets(request):
    """Ecran A1 — liste filtrable de tous les tickets."""
    recherche = request.GET.get("recherche", "").strip()
    liste = Ticket.objects.select_related("employe", "employe__departement")
    if recherche:
        liste = liste.filter(
            Q(objet__icontains=recherche)
            | Q(employe__nom_complet__icontains=recherche)
            | Q(employe__matricule__icontains=recherche)
        )

    return render(request, "administration/tickets.html", {
        "page": "tickets", "tickets": liste, "recherche": recherche,
    })


@admin_requis
def creer_ticket(request):
    """Bouton « + Créer un ticket » : dépôt d'un ticket au nom d'un employé."""
    valeurs, erreurs = {}, {}

    if request.method == "POST":
        valeurs = {champ: request.POST.get(champ, "").strip() for champ in (
            "employe", "type_ticket", "objet", "categorie", "description",
        )}
        if not valeurs["employe"]:
            erreurs["employe"] = "Choisissez l'employé concerné."
        if not valeurs["objet"]:
            erreurs["objet"] = "Indiquez l'objet du ticket."
        if not valeurs["description"]:
            erreurs["description"] = "Décrivez la demande."

        if not erreurs:
            Ticket.objects.create(
                employe_id=valeurs["employe"],
                type_ticket=valeurs["type_ticket"] or Ticket.DEMANDE,
                objet=valeurs["objet"],
                categorie=valeurs["categorie"],
                description=valeurs["description"],
            )
            return redirect("administration-web:tickets")

    return render(request, "administration/ticket_creation.html", {
        "page": "tickets",
        "employes": Employe.objects.order_by("nom_complet"),
        "valeurs": valeurs,
        "erreurs": erreurs,
    })


@admin_requis
def traiter_ticket(request, ticket_id):
    """Ecran A2 — réponse à un ticket (boutons Refuser / Enregistrer)."""
    ticket = get_object_or_404(
        Ticket.objects.select_related("employe", "employe__departement"), pk=ticket_id
    )

    if request.method == "POST":
        decision = request.POST.get("decision")
        if decision in (Ticket.TRAITE, Ticket.REFUSE):
            ticket.statut = decision
            ticket.reponse = request.POST.get("reponse", "").strip()
            ticket.date_traitement = timezone.now()
            ticket.traite_par = request.user
            ticket.save()
            return redirect("administration-web:tickets")

    return render(request, "administration/ticket_traitement.html", {
        "page": "tickets", "ticket": ticket,
    })


@admin_requis
def employes(request):
    """Ecran A3 — tableau du personnel avec recherche et filtre département."""
    recherche = request.GET.get("recherche", "").strip()
    departement_choisi = request.GET.get("departement", "")
    liste = Employe.objects.select_related("departement", "role")
    if recherche:
        liste = liste.filter(
            Q(matricule__icontains=recherche) | Q(nom_complet__icontains=recherche)
        )
    if departement_choisi:
        liste = liste.filter(departement_id=departement_choisi)

    return render(request, "administration/employes.html", {
        "page": "employes",
        "employes": liste,
        "departements": Departement.objects.all(),
        "roles": Role.objects.all(),
        "recherche": recherche,
        "departement_choisi": departement_choisi,
    })


@admin_requis
def changer_role(request, employe_id):
    """Colonne « Rôle » du tableau : bascule User / Admin."""
    if request.method == "POST":
        employe = get_object_or_404(Employe, pk=employe_id)
        employe.role = get_object_or_404(Role, pk=request.POST.get("role"))
        employe.save(update_fields=["role"])
    return redirect("administration-web:employes")


@admin_requis
def ajouter_employe(request):
    """Ecran « Contenu » — création d'une fiche et de son compte."""
    valeurs, erreurs = {}, {}

    if request.method == "POST":
        valeurs = {champ: request.POST.get(champ, "").strip() for champ in (
            "matricule", "nom_complet", "poste", "telephone", "email",
            "date_naissance", "departement", "role", "mot_de_passe",
        )}
        if not valeurs["matricule"]:
            erreurs["matricule"] = "Le matricule est obligatoire."
        elif Employe.objects.filter(matricule=valeurs["matricule"]).exists():
            erreurs["matricule"] = "Ce matricule existe déjà."
        if not valeurs["nom_complet"]:
            erreurs["nom_complet"] = "Le nom est obligatoire."

        if not erreurs:
            try:
                Employe.objects.create_user(
                    matricule=valeurs["matricule"],
                    nom_complet=valeurs["nom_complet"],
                    password=valeurs["mot_de_passe"] or valeurs["matricule"],
                    poste=valeurs["poste"],
                    telephone=valeurs["telephone"],
                    email=valeurs["email"],
                    date_naissance=valeurs["date_naissance"] or None,
                    departement_id=valeurs["departement"] or None,
                    role_id=valeurs["role"] or None,
                )
                return redirect("administration-web:employes")
            except IntegrityError:
                erreurs["general"] = "Enregistrement impossible, vérifiez les données saisies."

    return render(request, "administration/employe_form.html", {
        "page": "employes",
        "departements": Departement.objects.all(),
        "roles": Role.objects.all(),
        "valeurs": valeurs,
        "erreurs": erreurs,
    })


@admin_requis
def profil(request):
    """Ecran A4 — fiche de l'administrateur connecté."""
    return render(request, "administration/profil.html", {
        "page": "profil", "employe": request.user,
    })
