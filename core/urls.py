from django.contrib import admin
from django.urls import path, include

from entradas import views

from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi


# Documentación de la API REST
schema_view = get_schema_view(
    openapi.Info(
        title="API Diario Personal",
        default_version='v1',
        description="Documentación de la API REST del Diario Personal",
    ),
    public=False,
    permission_classes=(permissions.IsAuthenticated,),
)


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('entradas.urls')),
    path('', include('usuarios.urls')),

    # Documentación Swagger
    path(
        'swagger/',
        schema_view.with_ui('swagger', cache_timeout=0),
        name='schema-swagger-ui'
    ),

    # Documentación ReDoc
    path(
        'redoc/',
        schema_view.with_ui('redoc', cache_timeout=0),
        name='schema-redoc'
    ),
]

handler404 = views.error_404