from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Usuario, ClasificacionRiesgo, Incidencia, HistorialEstado

@admin.register(Usuario)
class CustomUsuarioAdmin(UserAdmin):
    list_display = ('username', 'email', 'rol', 'consentimiento_datos', 'is_staff')
    fieldsets = UserAdmin.fieldsets + (
        ('Perfil Municipal / Ciudadano', {'fields': ('rol', 'consentimiento_datos')}),
    )

@admin.register(ClasificacionRiesgo)
class ClasificacionRiesgoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'tipo_evento', 'nivel_riesgo', 'unidad_destino')
    list_filter = ('tipo_evento', 'nivel_riesgo', 'unidad_destino')

class HistorialInline(admin.TabularInline):
    model = HistorialEstado
    extra = 0
    readonly_fields = ('fecha_cambio',)

@admin.register(Incidencia)
class IncidenciaAdmin(admin.ModelAdmin):
    list_display = ('id', 'clasificacion', 'estado_actual', 'latitud', 'longitud', 'fecha_creacion')
    list_filter = ('estado_actual', 'clasificacion__unidad_destino', 'clasificacion__nivel_riesgo')
    inlines = [HistorialInline]

@admin.register(HistorialEstado)
class HistorialEstadoAdmin(admin.ModelAdmin):
    list_display = ('incidencia', 'estado', 'fecha_cambio', 'actualizado_por')
