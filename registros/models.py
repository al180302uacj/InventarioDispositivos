from django.db import models

# Create your models here.
class dispositivo (models.Model):
    marca = models.CharField(max_length=100)
    modelo = models.CharField(max_length=100)
    service_tag = models.CharField(max_length=100, blank=True, null=True)
    otro = models.CharField(max_length=100, blank=True, null=True)
    ubicacion = models.CharField(max_length=100)
    departamento = models.CharField(max_length=100)
    sistema_operativo = models.CharField("S.O", max_length=100)
    version_windows = models.CharField("W. Version", max_length=100)
    tipo_dispositivo = models.CharField(max_length=100)
    condicion = models.CharField(max_length=100)
    adquisicion = models.CharField(max_length=100)
    bel_control_tag = models.CharField(max_length=100, blank=True, null=True)
    foto_url = models.URLField("Foto (URL)", blank=True, null=True)

    def __str__(self):
        return f"{self.marca} {self.modelo} - {self.service_tag or 'Sin Service Tag'}"