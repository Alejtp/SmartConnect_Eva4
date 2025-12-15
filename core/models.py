from django.conf import settings
from django.db import models

class Departamento(models.Model):
    nombre = models.CharField(max_length=60, unique=True)

class Sensor(models.Model):
    class Estado(models.TextChoices):
        ACTIVO = "activo"
        INACTIVO = "inactivo"
        BLOQUEADO = "bloqueado"
        PERDIDO = "perdido"

    uid = models.CharField(max_length=64, unique=True)   # UID/MAC único
    estado = models.CharField(max_length=20, choices=Estado.choices, default=Estado.ACTIVO)
    departamento = models.ForeignKey(Departamento, on_delete=models.PROTECT, related_name="sensores")
    usuario = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True,
                            on_delete=models.SET_NULL, related_name="sensores")


class Barrera(models.Model):
    abierta = models.BooleanField(default=False)

class Evento(models.Model):
    class Tipo(models.TextChoices):
        ACCESO = "acceso"
        BARRERA = "barrera"

    tipo = models.CharField(max_length=20, choices=Tipo.choices)
    sensor = models.ForeignKey(Sensor, null=True, blank=True, on_delete=models.SET_NULL)
    permitido = models.BooleanField(null=True, blank=True)
    detalle = models.CharField(max_length=200, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

