from datetime import timedelta
from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from django.contrib import messages
from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Incidencia, ClasificacionRiesgo, HistorialEstado, Usuario
from .serializers import IncidenciaSerializer, ClasificacionRiesgoSerializer


# --- VISTAS API REST (Django REST Framework + JWT) ---

class ClasificacionRiesgoViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = ClasificacionRiesgo.objects.all()
    serializer_class = ClasificacionRiesgoSerializer
    permission_classes = [permissions.AllowAny]


class IncidenciaViewSet(viewsets.ModelViewSet):
    queryset = Incidencia.objects.select_related('clasificacion').prefetch_related('historial').all()
    serializer_class = IncidenciaSerializer

    def get_permissions(self):
        if self.action in ['list', 'retrieve', 'create']:
            return [permissions.AllowAny()]
        return [permissions.IsAuthenticated()]

    def perform_create(self, serializer):
        user = self.request.user if self.request.user.is_authenticated else None
        clasif = serializer.validated_data['clasificacion']
        expiracion = timezone.now() + timedelta(hours=6) if clasif.tipo_evento == 'TEMPORAL' else None
        incidencia = serializer.save(usuario=user, estado_actual='REPORTADO', fecha_expiracion=expiracion)
        HistorialEstado.objects.create(
            incidencia=incidencia,
            estado='REPORTADO',
            actualizado_por=user,
            observacion='Reporte registrado vía API REST.'
        )

    @action(detail=True, methods=['patch'], url_path='cambiar-estado')
    def cambiar_estado(self, request, pk=None):
        if not request.user.is_authenticated or request.user.rol not in ['DOM', 'TRANSITO', 'ADMIN']:
            return Response(
                {'detail': 'Solo funcionarios de DOM, Tránsito o Admin pueden cambiar estados.'},
                status=status.HTTP_403_FORBIDDEN
            )
        incidencia = self.get_object()
        nuevo_estado = request.data.get('estado')
        observacion = request.data.get('observacion', '')
        incidencia.estado_actual = nuevo_estado
        incidencia.save()
        HistorialEstado.objects.create(
            incidencia=incidencia,
            estado=nuevo_estado,
            actualizado_por=request.user,
            observacion=observacion
        )
        return Response(IncidenciaSerializer(incidencia).data)


# --- VISTAS WEB (Prototipo Ciudadano + Dashboard Municipal DOM / Tránsito) ---

def portal_ciudadano(request):
    clasificaciones = ClasificacionRiesgo.objects.all()
    incidencias = Incidencia.objects.select_related('clasificacion').all()

    if request.method == 'POST':
        clasif_id = request.POST.get('clasificacion')
        descripcion = request.POST.get('descripcion', '')
        latitud = float(request.POST.get('latitud') or -34.9854)
        longitud = float(request.POST.get('longitud') or -71.2394)
        foto = request.FILES.get('fotografia')

        clasif = get_object_or_404(ClasificacionRiesgo, id=clasif_id)
        expiracion = timezone.now() + timedelta(hours=6) if clasif.tipo_evento == 'TEMPORAL' else None
        user = request.user if request.user.is_authenticated else Usuario.objects.filter(username='ciudadano_demo').first()

        incidencia = Incidencia.objects.create(
            usuario=user,
            clasificacion=clasif,
            descripcion=descripcion,
            latitud=latitud,
            longitud=longitud,
            fotografia=foto,
            estado_actual='REPORTADO',
            fecha_expiracion=expiracion
        )
        HistorialEstado.objects.create(
            incidencia=incidencia,
            estado='REPORTADO',
            actualizado_por=user,
            observacion='Reporte ciudadano ingresado desde interfaz web.'
        )
        messages.success(request, f'Incidencia #{incidencia.id} reportada y derivada a {clasif.get_unidad_destino_display()}.')
        return redirect('portal_ciudadano')

    return render(request, 'incidencias/ciudadano.html', {
        'clasificaciones': clasificaciones,
        'incidencias': incidencias,
    })


def dashboard_municipal(request):
    estado_filtro = request.GET.get('estado', '')
    unidad_filtro = request.GET.get('unidad', '')
    riesgo_filtro = request.GET.get('riesgo', '')

    incidencias = Incidencia.objects.select_related('clasificacion').prefetch_related('historial').all()
    if estado_filtro:
        incidencias = incidencias.filter(estado_actual=estado_filtro)
    if unidad_filtro:
        incidencias = incidencias.filter(clasificacion__unidad_destino=unidad_filtro)
    if riesgo_filtro:
        incidencias = incidencias.filter(clasificacion__nivel_riesgo=riesgo_filtro)

    if request.method == 'POST':
        inc_id = request.POST.get('incidencia_id')
        nuevo_estado = request.POST.get('nuevo_estado')
        observacion = request.POST.get('observacion', '')
        inc = get_object_or_404(Incidencia, id=inc_id)
        inc.estado_actual = nuevo_estado
        inc.save()
        funcionario = request.user if request.user.is_authenticated else Usuario.objects.filter(username='inspector_dom').first()
        HistorialEstado.objects.create(
            incidencia=inc,
            estado=nuevo_estado,
            actualizado_por=funcionario,
            observacion=observacion or f'Estado actualizado a {nuevo_estado} desde Panel Municipal.'
        )
        messages.success(request, f'Estado de Incidencia #{inc.id} actualizado a {inc.get_estado_actual_display()}.')
        return redirect('dashboard_municipal')

    return render(request, 'incidencias/dashboard.html', {
        'incidencias': incidencias,
        'estado_filtro': estado_filtro,
        'unidad_filtro': unidad_filtro,
        'riesgo_filtro': riesgo_filtro,
    })
