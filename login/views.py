from rest_framework import status
from rest_framework.authtoken.models import Token
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .serializers import (
    ChangementMotDePasseSerializer,
    ConnexionSerializer,
    EmployeSerializer,
)


class ConnexionAPIView(APIView):
    """POST /api/login/connexion/ -> retourne un token et le profil."""

    permission_classes = [AllowAny]

    def post(self, request):
        serializer = ConnexionSerializer(data=request.data, context={"request": request})
        serializer.is_valid(raise_exception=True)
        employe = serializer.validated_data["employe"]
        token, _ = Token.objects.get_or_create(user=employe)
        return Response(
            {
                "token": token.key,
                "role": "ADMIN" if employe.est_admin else "EMPLOYE",
                "employe": EmployeSerializer(employe).data,
            }
        )


class DeconnexionAPIView(APIView):
    """POST /api/login/deconnexion/ -> invalide le token courant."""

    permission_classes = [IsAuthenticated]

    def post(self, request):
        Token.objects.filter(user=request.user).delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class MoiAPIView(APIView):
    """GET / PATCH /api/login/moi/ -> ecran Mon profil."""

    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response(EmployeSerializer(request.user).data)

    def patch(self, request):
        serializer = EmployeSerializer(request.user, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)


class ChangementMotDePasseAPIView(APIView):
    """POST /api/login/mot-de-passe/"""

    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = ChangementMotDePasseSerializer(
            data=request.data, context={"request": request}
        )
        serializer.is_valid(raise_exception=True)
        request.user.set_password(serializer.validated_data["nouveau_mot_de_passe"])
        request.user.save()
        Token.objects.filter(user=request.user).delete()
        return Response({"detail": "Mot de passe modifie, reconnectez-vous."})
