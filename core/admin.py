from django.contrib import admin
from .models import Departamento, Sensor, Evento, Barrera

@admin.register(Departamento)
class DepartamentoAdmin(admin.ModelAdmin):
    list_display = ("id", "nombre")
    search_fields = ("nombre",)

@admin.register(Sensor)
class SensorAdmin(admin.ModelAdmin):
    list_display = ("id", "uid", "estado", "departamento", "usuario")
    list_filter = ("estado", "departamento")
    search_fields = ("uid",)

@admin.register(Evento)
class EventoAdmin(admin.ModelAdmin):
    list_display = ("id", "tipo", "sensor", "permitido", "created_at")
    list_filter = ("tipo", "permitido", "created_at")
    search_fields = ("detalle",)

@admin.register(Barrera)
class BarreraAdmin(admin.ModelAdmin):
    list_display = ("id", "abierta")
    list_filter = ("abierta",)

