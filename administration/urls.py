from rest_framework.routers import DefaultRouter

from .views import (
    BulletinViewSet,
    DepartementViewSet,
    EmployeViewSet,
    RoleViewSet,
    TicketAdminViewSet,
)

app_name = "administration"

router = DefaultRouter()
router.register("employes", EmployeViewSet, basename="employes")
router.register("departements", DepartementViewSet, basename="departements")
router.register("roles", RoleViewSet, basename="roles")
router.register("tickets", TicketAdminViewSet, basename="tickets")
router.register("bulletins", BulletinViewSet, basename="bulletins")

urlpatterns = router.urls
