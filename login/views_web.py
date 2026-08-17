"""Vues HTML de l'application login (ecran 01 des maquettes)."""

from django.contrib.auth import authenticate, login as ouvrir_session, logout
from django.shortcuts import redirect, render


def page_connexion(request):
    if request.user.is_authenticated:
        return redirect(destination_apres_connexion(request.user))

    contexte = {}
    if request.method == "POST":
        matricule = request.POST.get("matricule", "").strip()
        employe = authenticate(
            request, username=matricule, password=request.POST.get("mot_de_passe", "")
        )
        if employe is None:
            contexte = {"erreur": "Matricule ou mot de passe incorrect.", "matricule": matricule}
        elif not employe.is_active:
            contexte = {"erreur": "Ce compte est désactivé.", "matricule": matricule}
        else:
            ouvrir_session(request, employe)
            return redirect(destination_apres_connexion(employe))

    return render(request, "login/connexion.html", contexte)


def page_deconnexion(request):
    logout(request)
    return redirect("login-web:connexion")


def destination_apres_connexion(employe):
    """L'administrateur arrive sur les tickets à traiter, l'employé sur son historique."""
    return "administration-web:tickets" if employe.est_admin else "employer-web:mes-tickets"
