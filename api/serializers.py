from rest_framework import serializers
from .models import InfoRestaurante, CategoriaMenu, Plato


class InfoRestauranteSerializer(serializers.ModelSerializer):
    """
    Serializer del modelo independiente (singleton).
    Devuelve un objeto JSON único con los datos del restaurante.
    La URL del logo se genera como URL absoluta (request en contexto).
    """
    class Meta:
        model = InfoRestaurante
        fields = [
            "id",
            "nombre_fantasia",
            "direccion",
            "telefono_reservas",
            "horario_atencion",
            "logo",
            "abierto_ahora",
        ]


class CategoriaMenuSerializer(serializers.ModelSerializer):
    """
    Serializer de categorías de la carta.
    """
    class Meta:
        model = CategoriaMenu
        fields = ["id", "nombre", "icono", "orden", "activa"]


class PlatoSerializer(serializers.ModelSerializer):
    """
    Serializer de platos.
    - categoria_nombre: campo de solo lectura que expone el nombre de la categoría padre.
    - imagen: ImageField que DRF convertirá a URL absoluta si recibe request en contexto.
    - Validaciones obligatorias:
        * validate_precio: precio > 0
        * validate_codigo: el código NO puede terminar con '-TST'
    """
    categoria_nombre = serializers.ReadOnlyField(source="categoria.nombre")

    class Meta:
        model = Plato
        fields = [
            "id",
            "codigo",
            "nombre",
            "descripcion",
            "precio",
            "imagen",
            "disponible",
            "es_vegano",
            "categoria",
            "categoria_nombre",
        ]

    def validate_precio(self, value):
        if value is None or value <= 0:
            raise serializers.ValidationError(
                "El precio debe ser mayor a cero."
            )
        return value

    def validate_codigo(self, value):
        if value and value.upper().endswith("-TST"):
            raise serializers.ValidationError(
                "Codigo reservado para pruebas internas"
            )
        return value