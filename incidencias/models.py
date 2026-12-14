from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils import timezone


class Usuario(AbstractUser):
    ROLES = (
        ('CIUDADANO', 'Ciudadano'),
        ('DOM', 'Funcionario Dirección de Obras Municipales'),
        ('TRANSITO', 'Funcionario Dirección de Tránsito'),
        ('ADMIN', 'Administrador del Sistema'),
    )
    rol = models.CharField(max_length=20, choices=ROLES, default='CIUDADANO')
    consentimiento_datos = models.BooleanField(
        default=True,
        help_text="Consentimiento informado según Ley N.º 19.628 y Ley N.º 21.719"
    )

    def __str__(self):
        return f"{self.username} ({self.get_rol_display()})"


class ClasificacionRiesgo(models.Model):
    TIPO_EVENTO = (
        ('PERSISTENTE', 'Persistente (Bache / Infraestructura)'),
        ('TEMPORAL', 'Temporal (Calle inundada / Corte / Semáforo)'),
    )
    NIVEL_AFECTACION = (
        ('PEATONAL', 'Riesgo Peatonal'),
        ('CICLISTA', 'Riesgo Ciclista'),
        ('MOTORIZADO', 'Riesgo Motorizado'),
    )
    UNIDAD_RESPONSABLE = (
        ('DOM', 'Dirección de Obras Municipales'),
        ('TRANSITO', 'Dirección de Tránsito'),
    )
    nombre = models.CharField(max_length=100)
    tipo_evento = models.CharField(max_length=15, choices=TIPO_EVENTO, default='PERSISTENTE')
    nivel_riesgo = models.CharField(max_length=15, choices=NIVEL_AFECTACION, default='MOTORIZADO')
    unidad_destino = models.CharField(max_length=15, choices=UNIDAD_RESPONSABLE, default='DOM')

    class Meta:
        verbose_name = "Clasificación de Riesgo"
        verbose_name_plural = "Clasificaciones de Riesgo"

    def __str__(self):
        return f"{self.get_tipo_evento_display().split(' ')[0]} - {self.nombre} ({self.get_nivel_riesgo_display()})"


class Incidencia(models.Model):
    ESTADOS = (
        ('REPORTADO', 'Reportado'),
        ('VERIFICADO', 'Verificado'),
        ('EN_REPARACION', 'En Reparación'),
        ('SOLUCIONADO', 'Solucionado'),
        ('EXPIRADO', 'Expirado (Evento Temporal)'),
    )
    usuario = models.ForeignKey(Usuario, on_delete=models.SET_NULL, null=True, blank=True, related_name='reportes')
    clasificacion = models.ForeignKey(ClasificacionRiesgo, on_delete=models.PROTECT, related_name='incidencias')
    descripcion = models.TextField(blank=True)
    latitud = models.FloatField(default=-34.9854)
    longitud = models.FloatField(default=-71.2394)
    fotografia = models.ImageField(upload_to='evidencias/', null=True, blank=True)
    estado_actual = models.CharField(max_length=20, choices=ESTADOS, default='REPORTADO')
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_expiracion = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ['-fecha_creacion']

    @property
    def esta_expirado(self):
        if self.fecha_expiracion and timezone.now() > self.fecha_expiracion:
            return True
        return self.estado_actual == 'EXPIRADO'

    def __str__(self):
        return f"#{self.id} - {self.clasificacion.nombre} [{self.estado_actual}]"


class HistorialEstado(models.Model):
    incidencia = models.ForeignKey(Incidencia, on_delete=models.CASCADE, related_name='historial')
    estado = models.CharField(max_length=20)
    fecha_cambio = models.DateTimeField(auto_now_add=True)
    actualizado_por = models.ForeignKey(Usuario, on_delete=models.SET_NULL, null=True, blank=True)
    observacion = models.CharField(max_length=255, blank=True)

    class Meta:
        verbose_name = "Historial de Estado"
        verbose_name_plural = "Historial de Estados"
        ordering = ['-fecha_cambio']

    def __str__(self):
        return f"Incidencia #{self.incidencia_id} -> {self.estado}"
