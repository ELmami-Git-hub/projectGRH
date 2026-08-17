"""Routage principal du projet GRH.

  - pages HTML  : /                (connexion), /employer/..., /administration/...
  - API REST    : /api/login/, /api/employer/, /api/admin/
"""

from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    # Interface d'administration native de Django (outil technique)
    path("django-admin/", admin.site.urls),

    # Pages HTML reprenant les maquettes Figma
    path("", include("login.urls_web")),
    path("employer/", include("employer.urls_web")),
    path("administration/", include("administration.urls_web")),

    # API REST
    path("api/login/", include("login.urls")),
    path("api/employer/", include("employer.urls")),
    path("api/admin/", include("administration.urls")),
]
