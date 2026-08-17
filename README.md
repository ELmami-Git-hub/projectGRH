# Projet GRH - Gestion des Ressources Humaines

Backend Django + Django REST Framework organise en **3 applications** :

| Application      | Role                                                                 |
|------------------|----------------------------------------------------------------------|
| `login`          | Authentification par matricule + modeles `Role`, `Departement`, `Employe` |
| `employer`       | Espace employe : mes tickets (reclamations / demandes), mes bulletins de paie |
| `administration` | Espace administrateur : gestion des employes, traitement des tickets, paie |

> Remarque : le dossier de la 3e app s'appelle `administration` et non `admin`,
> car `admin` est deja le label reserve par `django.contrib.admin` (Django refuse
> deux apps portant le meme label). L'API reste exposee sous `/api/admin/`.

## Arborescence

```
grh_project/
├── manage.py
├── requirements.txt
├── config/                  # settings, urls, wsgi, asgi
├── static/css/grh.css       # style commun repris des maquettes
├── login/
│   ├── models.py            # Role, Departement, Employe (AUTH_USER_MODEL)
│   ├── managers.py          # creation de comptes par matricule
│   ├── serializers.py       # Connexion, Employe, Departement, Role
│   ├── permissions.py       # EstAdmin, EstEmploye
│   ├── views.py / urls.py           # API REST
│   ├── views_web.py / urls_web.py   # pages HTML
│   └── templates/login/             # 01 Connexion
├── employer/
│   ├── models.py            # Ticket, BulletinPaie
│   ├── serializers.py
│   ├── views.py / urls.py           # API REST
│   ├── views_web.py / urls_web.py   # pages HTML
│   └── templates/employer/          # 02 a 05
└── administration/
    ├── serializers.py       # Employe (creation), Ticket, Traitement, Bulletin
    ├── views.py / urls.py           # API REST
    ├── views_web.py / urls_web.py   # pages HTML
    ├── templates/administration/    # A1 a A4 + ajout d'employe
    └── management/commands/init_grh.py   # jeu de donnees de test
```

## Installation

```bash
python -m venv venv
source venv/bin/activate        # Windows : venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py init_grh       # cree les roles + 2 comptes de test
python manage.py runserver
```

Comptes de test : administrateur `25001 / admin1234`, employe `25223 / employe1234`.

## Pages HTML (maquettes Figma)

Chaque application porte ses propres gabarits, dans `<app>/templates/<app>/`.
Le style commun est dans `static/css/grh.css` (navy #16233F, accent #2563EB).

| Ecran Figma | URL | Fichier |
|---|---|---|
| 01 - Connexion | `/` | `login/templates/login/connexion.html` |
| 02 - Mes Tickets | `/employer/tickets/` | `employer/templates/employer/mes_tickets.html` |
| 03 - Ticket (creation) | `/employer/tickets/nouveau/` | `employer/templates/employer/ticket_form.html` |
| 04 - Bulletin de paie | `/employer/bulletin/` | `employer/templates/employer/bulletin.html` |
| 05 - Mon profil | `/employer/profil/` | `employer/templates/employer/profil.html` |
| A1 - Tickets | `/administration/tickets/` | `administration/templates/administration/tickets.html` |
| Creer un ticket (admin) | `/administration/tickets/nouveau/` | `administration/templates/administration/ticket_creation.html` |
| A2 - Ticket (traitement) | `/administration/tickets/<id>/traiter/` | `administration/templates/administration/ticket_traitement.html` |
| A3 - Gestion des employes | `/administration/employes/` | `administration/templates/administration/employes.html` |
| Contenu - Ajouter un employe | `/administration/employes/nouveau/` | `administration/templates/administration/employe_form.html` |
| A4 - Profil administrateur | `/administration/profil/` | `administration/templates/administration/profil.html` |

Apres connexion, l'administrateur arrive sur `/administration/tickets/` et
l'employe sur `/employer/tickets/`. Un employe qui tente d'ouvrir une page
d'administration est renvoye vers son espace.

## Points d'entree de l'API

### Authentification (`login`)
| Methode | URL | Description |
|---|---|---|
| POST | `/api/login/connexion/` | `{"matricule": "...", "mot_de_passe": "..."}` -> token + profil |
| POST | `/api/login/deconnexion/` | invalide le token |
| GET / PATCH | `/api/login/moi/` | ecran Mon profil |
| POST | `/api/login/mot-de-passe/` | changement de mot de passe |

### Espace employe (`employer`)
| Methode | URL | Description |
|---|---|---|
| GET | `/api/employer/tickets/` | historique (filtres `?statut=`, `?type=`) |
| POST | `/api/employer/tickets/` | deposer une reclamation ou une demande |
| GET | `/api/employer/bulletins/` | bulletins (filtres `?annee=`, `?mois=`) |

### Espace administrateur (`administration`)
| Methode | URL | Description |
|---|---|---|
| GET / POST | `/api/admin/employes/` | liste (`?recherche=`, `?departement=`) et ajout |
| PUT / PATCH / DELETE | `/api/admin/employes/<id>/` | modification, suppression |
| POST | `/api/admin/employes/<id>/role/` | changer le role (User / Admin) |
| GET | `/api/admin/tickets/` | tous les tickets (`?recherche=`, `?statut=`) |
| POST | `/api/admin/tickets/<id>/traiter/` | `{"statut": "TRAITE"\|"REFUSE", "reponse": "..."}` |

Statuts d'un ticket : `EN_ATTENTE` (affiche « Nouveau »), `EN_COURS` (« En cours »),
`TRAITE`, `REFUSE`. La couleur du badge vient de `Ticket.classe_badge`.
| GET / POST | `/api/admin/bulletins/` | generation et suivi de la paie |
| GET / POST | `/api/admin/departements/` | departements |
| GET | `/api/admin/roles/` | roles disponibles |

Le token s'envoie dans l'en-tete : `Authorization: Token <cle>`.

## Exemple

```bash
curl -X POST http://127.0.0.1:8000/api/login/connexion/ \
     -H "Content-Type: application/json" \
     -d '{"matricule": "25223", "mot_de_passe": "employe1234"}'

curl http://127.0.0.1:8000/api/employer/tickets/ \
     -H "Authorization: Token <cle_recue>"
```
