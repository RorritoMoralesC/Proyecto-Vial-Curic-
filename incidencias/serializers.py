from rest_framework import serializers
from .models import Incidencia, ClasificacionRiesgo, HistorialEstado


class ClasificacionRiesgoSerializer(serializers.ModelSerializer):
    class Meta:
        model = ClasificacionRiesgo
        fields = '__all__'


class HistorialEstadoSerializer(serializers.ModelSerializer):
    class Meta:
        model = HistorialEstado
        fields = ['id', 'estado', 'fecha_cambio', 'observacion']


class IncidenciaSerializer(serializers.ModelSerializer):
    """Serializer público anonimizado (Ley N.º 19.628 y Ley N.º 21.719)."""
    clasificacion_detalle = ClasificacionRiesgoSerializer(source='clasificacion', read_only=True)
    historial = HistorialEstadoSerializer(many=True, read_only=True)

    class Meta:
        model = Incidencia
        fields = [
            'id', 'clasificacion', 'clasificacion_detalle', 'descripcion',
            'latitud', 'longitud', 'fotografia', 'estado_actual',
            'fecha_creacion', 'fecha_expiracion', 'historial'
        ]
        read_only_fields = ['estado_actual', 'fecha_creacion']
