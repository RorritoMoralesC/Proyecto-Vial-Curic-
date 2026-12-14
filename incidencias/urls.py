from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    IncidenciaViewSet,
    ClasificacionRiesgoViewSet,
    portal_ciudadano,
    dashboard_municipal,
)

router = DefaultRouter()
router.register(r'incidencias', IncidenciaViewSet, basename='api-incidencias')
router.register(r'clasificaciones', ClasificacionRiesgoViewSet, basename='api-clasificaciones')

urlpatterns = [
    path('', portal_ciudadano, name='portal_ciudadano'),
    path('municipal/', dashboard_municipal, name='dashboard_municipal'),
    path('api/v1/', include(router.urls)),
]
