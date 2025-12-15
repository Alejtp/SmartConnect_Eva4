from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.exceptions import NotFound
from django.http import Http404

from .models import Departamento, Sensor, Evento, Barrera
from .serializers import DepartamentoSerializer, SensorSerializer, EventoSerializer, BarreraSerializer
from .permissions import IsAdminOrReadOnly
from django.http import JsonResponse

def info(request):
    return JsonResponse({
        "autor": ["Alejandro Tapia"],
        "asignatura": "Back End",
        "proyecto": "Evaluacion 4 Back End -ApiSmartConnect",
        "descripcion": "Backend para administrar sensores RFID, accesos, eventos y barrera con JWT.",
        "version": "1.0",
    })


class DepartamentoViewSet(viewsets.ModelViewSet):
    queryset = Departamento.objects.all()
    serializer_class = DepartamentoSerializer
    permission_classes = [IsAuthenticated, IsAdminOrReadOnly]

    def get_object(self):
        try:
            return super().get_object()
        except Http404:
            raise NotFound("Departamento no encontrado")

class SensorViewSet(viewsets.ModelViewSet):
    queryset = Sensor.objects.all()
    serializer_class = SensorSerializer
    permission_classes = [IsAuthenticated, IsAdminOrReadOnly]

    def get_object(self):
        try:
            return super().get_object()
        except Http404:
            raise NotFound("Sensor no encontrado")

    @action(detail=False, methods=["post"], permission_classes=[IsAuthenticated])
    def validar(self, request):
        uid = (request.data.get("uid") or "").strip()
        if not uid:
            return Response({"error": "uid requerido"}, status=status.HTTP_400_BAD_REQUEST)

        sensor = Sensor.objects.filter(uid=uid).first()
        if not sensor:
            Evento.objects.create(tipo="acceso", permitido=False, detalle="UID no registrado")
            return Response({"permitido": False, "motivo": "UID no registrado"}, status=status.HTTP_404_NOT_FOUND)

        if sensor.estado != Sensor.Estado.ACTIVO:
            Evento.objects.create(tipo="acceso", sensor=sensor, permitido=False, detalle=f"Estado {sensor.estado}")
            return Response({"permitido": False, "motivo": f"Sensor {sensor.estado}"}, status=status.HTTP_403_FORBIDDEN)

        Evento.objects.create(tipo="acceso", sensor=sensor, permitido=True, detalle="Acceso permitido")
        return Response({"permitido": True, "motivo": "OK"}, status=status.HTTP_200_OK)

class EventoViewSet(viewsets.ModelViewSet):
    queryset = Evento.objects.all().order_by("-created_at")
    serializer_class = EventoSerializer
    permission_classes = [IsAuthenticated, IsAdminOrReadOnly]

class BarreraViewSet(viewsets.ModelViewSet):
    queryset = Barrera.objects.all()
    serializer_class = BarreraSerializer
    permission_classes = [IsAuthenticated, IsAdminOrReadOnly]
