from rest_framework.routers import DefaultRouter

from .views import MesBulletinsViewSet, MesTicketsViewSet

app_name = "employer"

router = DefaultRouter()
router.register("tickets", MesTicketsViewSet, basename="mes-tickets")
router.register("bulletins", MesBulletinsViewSet, basename="mes-bulletins")

urlpatterns = router.urls
