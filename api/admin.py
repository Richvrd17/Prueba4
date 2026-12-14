from django.contrib import admin
from .models import InfoRestaurante, CategoriaMenu, Plato


@admin.register(InfoRestaurante)
class InfoRestauranteAdmin(admin.ModelAdmin):
    list_display = ("nombre_fantasia", "abierto_ahora", "telefono_reservas")


@admin.register(CategoriaMenu)
class CategoriaMenuAdmin(admin.ModelAdmin):
    list_display = ("nombre", "orden", "activa")
    list_filter = ("activa",)
    ordering = ("orden",)


@admin.register(Plato)
class PlatoAdmin(admin.ModelAdmin):
    list_display = ("codigo", "nombre", "categoria", "precio", "disponible", "es_vegano")
    list_filter = ("disponible", "es_vegano", "categoria")
    search_fields = ("codigo", "nombre", "descripcion")