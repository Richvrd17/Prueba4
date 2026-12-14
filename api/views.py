from rest_framework import viewsets, generics
from rest_framework.permissions import AllowAny, IsAuthenticatedOrReadOnly
from rest_framework.parsers import MultiPartParser, FormParser, JSONParser

from .models import InfoRestaurante, CategoriaMenu, Plato
from .serializers import (
    InfoRestauranteSerializer,
    CategoriaMenuSerializer,
    PlatoSerializer,
)


class InfoRestauranteView(generics.RetrieveAPIView):
    """
    GET /api/restaurante/
    Devuelve un OBJETO JSON único (no array) con la info del restaurante.
    Acceso: Público (AllowAny).
    """
    serializer_class = InfoRestauranteSerializer
    permission_classes = [AllowAny]

    def get_object(self):
        # Devuelve el primer (y único) registro de InfoRestaurante.
        # Si no existe ninguno, devuelve None -> DRF responde 404.
        return InfoRestaurante.objects.first()


class CategoriaMenuViewSet(viewsets.ModelViewSet):
    """
    /api/categorias/
    GET (lista y detalle): público.
    POST/PUT/PATCH/DELETE: requiere JWT (IsAuthenticatedOrReadOnly).
    Solo devuelve categorías activas en el listado.
    """
    serializer_class = CategoriaMenuSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        return CategoriaMenu.objects.filter(activa=True).order_by("orden", "id")


class PlatoViewSet(viewsets.ModelViewSet):
    """
    /api/platos/
    GET (lista y detalle): público.
    POST/PATCH/DELETE: requiere JWT (IsAuthenticatedOrReadOnly).

    Parsers: acepta JSON (sin imagen) y multipart/form-data (con imagen).
    """
    queryset = Plato.objects.all().order_by("id")
    serializer_class = PlatoSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    parser_classes = [MultiPartParser, FormParser, JSONParser]