from datetime import timedelta
from django.core.management.base import BaseCommand
from django.utils import timezone
from incidencias.models import Usuario, ClasificacionRiesgo, Incidencia, HistorialEstado


class Command(BaseCommand):
    help = 'Crea usuarios de prueba, clasificaciones y reportes iniciales de Curicó'

    def handle(self, *args, **kwargs):
        admin_u, created = Usuario.objects.get_or_create(
            username='admin',
            defaults={'email': 'admin@curico.cl', 'rol': 'ADMIN', 'is_staff': True, 'is_superuser': True}
        )
        if created:
            admin_u.set_password('admin1234')
            admin_u.save()

        dom_u, created = Usuario.objects.get_or_create(
            username='inspector_dom',
            defaults={'email': 'dom@curico.cl', 'rol': 'DOM', 'is_staff': True}
        )
        if created:
            dom_u.set_password('curico2026')
            dom_u.save()

        transito_u, created = Usuario.objects.get_or_create(
            username='inspector_transito',
            defaults={'email': 'transito@curico.cl', 'rol': 'TRANSITO', 'is_staff': True}
        )
        if created:
            transito_u.set_password('curico2026')
            transito_u.save()

        ciud_u, created = Usuario.objects.get_or_create(
            username='ciudadano_demo',
            defaults={'email': 'vecino@curico.cl', 'rol': 'CIUDADANO'}
        )
        if created:
            ciud_u.set_password('curico2026')
            ciud_u.save()

        c1, _ = ClasificacionRiesgo.objects.get_or_create(
            nombre='Bache profundo en calzada',
            tipo_evento='PERSISTENTE',
            nivel_riesgo='MOTORIZADO',
            unidad_destino='DOM'
        )
        c2, _ = ClasificacionRiesgo.objects.get_or_create(
            nombre='Vereda fracturada sin accesibilidad',
            tipo_evento='PERSISTENTE',
            nivel_riesgo='PEATONAL',
            unidad_destino='DOM'
        )
        c3, _ = ClasificacionRiesgo.objects.get_or_create(
            nombre='Calle inundada por lluvias',
            tipo_evento='TEMPORAL',
            nivel_riesgo='MOTORIZADO',
            unidad_destino='TRANSITO'
        )
        c4, _ = ClasificacionRiesgo.objects.get_or_create(
            nombre='Ciclovía obstruida / señalética caída',
            tipo_evento='TEMPORAL',
            nivel_riesgo='CICLISTA',
            unidad_destino='TRANSITO'
        )

        if not Incidencia.objects.exists():
            inc1 = Incidencia.objects.create(
                usuario=ciud_u,
                clasificacion=c1,
                descripcion='Bache de 40 cm en Av. Manso de Velasco esquina Prat.',
                latitud=-34.9848,
                longitud=-71.2392,
                estado_actual='VERIFICADO'
            )
            HistorialEstado.objects.create(incidencia=inc1, estado='REPORTADO', actualizado_por=ciud_u, observacion='Reporte inicial.')
            HistorialEstado.objects.create(incidencia=inc1, estado='VERIFICADO', actualizado_por=dom_u, observacion='Verificado por inspector DOM.')

            inc2 = Incidencia.objects.create(
                usuario=ciud_u,
                clasificacion=c3,
                descripcion='Acumulación de agua bajo paso nivel Freire.',
                latitud=-34.9881,
                longitud=-71.2425,
                estado_actual='REPORTADO',
                fecha_expiracion=timezone.now() + timedelta(hours=6)
            )
            HistorialEstado.objects.create(incidencia=inc2, estado='REPORTADO', actualizado_por=ciud_u, observacion='Alerta temporal de ruta.')

        self.stdout.write(self.style.SUCCESS('Datos iniciales de Curicó cargados correctamente.'))
