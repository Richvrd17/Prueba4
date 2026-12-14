from django.db import models


class InfoRestaurante(models.Model):
    """
    Modelo independiente (singleton): configuración global del restaurante.
    Solo debe existir un registro en la base de datos.
    """
    nombre_fantasia = models.CharField(max_length=200)
    direccion = models.CharField(max_length=300)
    telefono_reservas = models.CharField(max_length=50)
    horario_atencion = models.CharField(max_length=200)
    logo = models.ImageField(upload_to="logos/", blank=True, null=True)
    abierto_ahora = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Info Restaurante"
        verbose_name_plural = "Info Restaurante"

    def __str__(self):
        return self.nombre_fantasia


class CategoriaMenu(models.Model):
    """
    Modelo padre: categorías de la carta (Burgers, Coctelería, etc.).
    """
    nombre = models.CharField(max_length=100)
    icono = models.CharField(max_length=50, blank=True, default="")
    orden = models.IntegerField(default=0)
    activa = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Categoría del Menú"
        verbose_name_plural = "Categorías del Menú"
        ordering = ["orden", "id"]

    def __str__(self):
        return self.nombre


class Plato(models.Model):
    """
    Modelo hijo: platos de la carta. FK a CategoriaMenu.
    Incluye imagen (ImageField) y campos de disponibilidad/vegano.
    """
    codigo = models.CharField(max_length=50, unique=True)
    nombre = models.CharField(max_length=200)
    descripcion = models.TextField(blank=True, default="")
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    imagen = models.ImageField(upload_to="platos/", blank=True, null=True)
    disponible = models.BooleanField(default=True)
    es_vegano = models.BooleanField(default=False)
    categoria = models.ForeignKey(
        CategoriaMenu,
        on_delete=models.CASCADE,
        related_name="platos",
    )

    class Meta:
        verbose_name = "Plato"
        verbose_name_plural = "Platos"
        ordering = ["id"]

    def __str__(self):
        return f"{self.codigo} - {self.nombre}"