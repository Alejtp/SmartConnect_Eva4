from rest_framework import serializers
from .models import Departamento, Sensor, Evento, Barrera

class DepartamentoSerializer(serializers.ModelSerializer):
    def validate_nombre(self, value):
        if len(value.strip()) < 3:
            raise serializers.ValidationError("El nombre debe tener mínimo 3 caracteres.")
        return value

    class Meta:
        model = Departamento
        fields = "__all__"

class SensorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Sensor
        fields = "__all__"

    def validate_uid(self, value):
        if len(value.strip()) < 4:
            raise serializers.ValidationError("UID inválido.")
        return value

class EventoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Evento
        fields = "__all__"

class BarreraSerializer(serializers.ModelSerializer):
    class Meta:
        model = Barrera
        fields = "__all__"
