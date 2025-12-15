from django.contrib import admin
from django.urls import path, include
from django.http import JsonResponse

# JWT
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

urlpatterns = [
    # Admin Django
    path("admin/", admin.site.urls),

    # Autenticación JWT
    path("api/auth/login/", TokenObtainPairView.as_view(), name="jwt_login"),
    path("api/auth/refresh/", TokenRefreshView.as_view(), name="jwt_refresh"),

    # API Core
    path("api/", include("core.urls")),
]


# Respuesta JSON para rutas no encontradas (API)
def api_404(request, exception=None):
    return JsonResponse({"error": "Ruta no encontrada"}, status=404)


handler404 = api_404
