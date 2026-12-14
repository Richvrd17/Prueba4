from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

from .views import (
    InfoRestauranteView,
    CategoriaMenuViewSet,
    PlatoViewSet,
)

# Router para los ViewSets (categorias y platos)
router = DefaultRouter()
router.register(r"categorias", CategoriaMenuViewSet, basename="categorias")
router.register(r"platos", PlatoViewSet, basename="platos")

urlpatterns = [
    # GET /api/restaurante/
    path("restaurante/", InfoRestauranteView.as_view(), name="restaurante"),

    # GET/POST/PATCH/DELETE /api/categorias/ y /api/platos/
    path("", include(router.urls)),

    # JWT (SimpleJWT)
    path("token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
]