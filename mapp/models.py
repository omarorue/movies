from django.db import models
from django.contrib import admin
from django.core.exceptions import ValidationError
from django.utils.html import format_html

# Create your models here.

class Gender (models.Model):
    name = models.CharField(max_length=50, verbose_name="Genero")
    created = models.DateTimeField (auto_now=True)
    updated = models.DateTimeField (auto_now_add=True)

    def __str__(self):
        return f"{self.name}"
    
    class Meta:
        verbose_name_plural = "Generos"
        verbose_name = "Genero"
        ordering = ["name"]

class Company (models.Model):
    name = models.CharField(max_length=50, verbose_name="Compañia")
    created = models.DateTimeField (auto_now=True)
    updated = models.DateTimeField (auto_now_add=True)

    def __str__(self):
        return (f"{self.name}")
    
    class Meta:
        verbose_name_plural = "Compañias"
        verbose_name = "Compañia"
        ordering = ["name"]


class Movie (models.Model):
    name = models.CharField(max_length=50, verbose_name="Pelicula")
    description = models.TextField (verbose_name="Sinopsis")
    RATING = [
        (1, "Mala"),
        (2, "Mediocre"),
        (3, "Buena"),
        (4, "Muy Buena"),
        (5, "Exelente"),
    ]
    rating = models.PositiveSmallIntegerField(choices=RATING)
    premiere = models.PositiveSmallIntegerField(verbose_name="Año de estreno", null=False, blank =False)
    company = models.ForeignKey(Company, verbose_name="Compañia", on_delete=models.CASCADE)
    genders = models.ManyToManyField(Gender, verbose_name="Generos")
    image = models.ImageField(verbose_name="Cover", upload_to="covers", null=True, blank=True)
    created = models.DateTimeField (auto_now=True)
    updated = models.DateTimeField (auto_now_add=True)

    def __str__(self):
        return f"{self.name}"
    
    def clean(self):
        super().clean()
        if self.premiere < 1900:
            raise ValidationError ({'premiere': "Año no puede ser anterior al año 1900"})
    
    class Meta:
        verbose_name_plural = "Peliculas"
        verbose_name = "Pelicula"
        ordering = ["name"]

    """
        format_html() no debe usarse con f-strings, porque internamente escapa los parámetros para evitar XSS. 
        Al mezclarlo con un f-string, Django pierde el control del escape y aparecen errores o 
        comportamientos inesperados.
    """

    @admin.display(ordering="rating")
    def estrellas (self):
        sr = self.rating 
        st =  sr * "*"
        return format_html("<span style='color:red'>{}  ({})</span>", st, sr)
    
    @admin.display(ordering="name")
    def pelicula (self):
        return format_html("<span style='color:green';>{}</span>", self.name.upper())

    @admin.display(ordering="description")
    def sinopsis (self):
        return format_html("<span style='color:blue';>{}</span>", self.description[:20]+"...")        
