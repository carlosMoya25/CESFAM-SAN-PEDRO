"""Evidencia ejecutable de las historias base; no modifica la base del VPS."""
from datetime import timedelta
from io import BytesIO

from django.conf import settings
from django.contrib.auth.models import Group
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone
from pypdf import PdfReader

from inventario.models import Articulo, CategoriaArticulo
from organizacion.models import Anexo, Departamento
from requerimientos.models import EstadoRequerimiento, HistorialRequerimiento, Prioridad, Requerimiento, TipoRequerimiento
from usuarios.models import Usuario


class HistoriasBaseTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.anexo = Anexo.objects.create(nombre="Ubicación A")
        cls.departamento = Departamento.objects.create(nombre="Informática de prueba")
        cls.funcionario = Usuario.objects.create_user(
            email="funcionario@trazabilidad.example", password="Clave-Prueba-2026!",
            nombres="Funcionario", apellido_paterno="Prueba", anexo=cls.anexo,
        )
        cls.otro = Usuario.objects.create_user(email="otro@trazabilidad.example")
        cls.tecnico = Usuario.objects.create_user(email="tecnico@trazabilidad.example")
        cls.segundo = Usuario.objects.create_user(email="segundo@trazabilidad.example")
        rol = Group.objects.get(name="Técnico TI")
        cls.tecnico.groups.add(rol)
        cls.segundo.groups.add(rol)
        cls.admin = Usuario.objects.create_superuser(email="admin@trazabilidad.example", password="Clave-Prueba-2026!")

    def solicitud(self, **extra):
        datos = dict(titulo="Solicitud de prueba", descripcion="Problema del equipo",
                     solicitante=self.funcionario, anexo=self.anexo,
                     tipo_requerimiento=TipoRequerimiento.objects.get(nombre="Hardware"),
                     prioridad=Prioridad.objects.get(nombre="Media"),
                     estado=EstadoRequerimiento.objects.get(nombre="Pendiente"))
        return Requerimiento.objects.create(**(datos | extra))

    def test_hu01_login_valido_invalido_y_cierre_de_sesion(self):
        url = reverse("login")
        respuesta = self.client.post(url, {"username": self.funcionario.email, "password": "Clave-Prueba-2026!"})
        self.assertEqual(respuesta.status_code, 302)
        self.assertEqual(int(self.client.session["_auth_user_id"]), self.funcionario.pk)
        self.client.post(reverse("logout"))
        self.assertNotIn("_auth_user_id", self.client.session)
        respuesta = self.client.post(url, {"username": self.funcionario.email, "password": "incorrecta"})
        self.assertEqual(respuesta.status_code, 200)
        self.assertNotIn("_auth_user_id", self.client.session)
        self.assertEqual(self.client.get(reverse("mis_requerimientos")).status_code, 302)

    def test_hu01_bloqueo_al_tercer_intento_y_configuracion_quince_minutos(self):
        self.assertEqual(settings.AXES_FAILURE_LIMIT, 3)
        self.assertEqual(settings.AXES_COOLOFF_TIME, timedelta(minutes=15))
        datos = {"username": self.funcionario.email, "password": "incorrecta"}
        for _ in range(2):
            self.assertEqual(self.client.post(reverse("login"), datos).status_code, 200)
        self.assertEqual(self.client.post(reverse("login"), datos).status_code, 429)
        datos["password"] = "Clave-Prueba-2026!"
        self.assertEqual(self.client.post(reverse("login"), datos).status_code, 429)
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_hu02_listado_propio_y_detalle_ajeno_rechazado(self):
        propia = self.solicitud(titulo="PROPIA-TRAZABILIDAD")
        ajena = self.solicitud(titulo="AJENA-TRAZABILIDAD", solicitante=self.otro)
        self.client.force_login(self.funcionario)
        respuesta = self.client.get(reverse("mis_requerimientos"))
        self.assertContains(respuesta, propia.titulo)
        self.assertNotContains(respuesta, ajena.titulo)
        self.assertEqual(self.client.get(reverse("detalle_requerimiento", args=[ajena.pk])).status_code, 404)

    def test_hu03_hu04_creacion_con_autoria_estado_e_historial(self):
        self.client.force_login(self.funcionario)
        datos = {"titulo": "Registro con historial", "descripcion": "Equipo sin imagen",
                 "anexo": self.anexo.pk, "departamento": self.departamento.pk,
                 "tipo_requerimiento": TipoRequerimiento.objects.get(nombre="Hardware").pk,
                 "prioridad": Prioridad.objects.get(nombre="Media").pk,
                 "solicitante": self.otro.pk}
        self.assertEqual(self.client.post(reverse("crear_requerimiento"), datos).status_code, 302)
        registro = Requerimiento.objects.get(titulo=datos["titulo"])
        self.assertEqual(registro.solicitante, self.funcionario)
        self.assertEqual(registro.estado.nombre, "Pendiente")
        evento = HistorialRequerimiento.objects.get(requerimiento=registro)
        self.assertEqual(evento.usuario, self.funcionario)
        self.assertEqual(evento.accion, "Requerimiento creado")
        respuesta = self.client.get(reverse("detalle_requerimiento", args=[registro.pk]))
        self.assertContains(respuesta, evento.accion)

    def test_hu05_panel_segun_rol(self):
        for usuario, esperado in [(self.funcionario, 403), (self.tecnico, 200), (self.admin, 200)]:
            with self.subTest(usuario=usuario.pk):
                self.client.force_login(usuario)
                self.assertEqual(self.client.get(reverse("panel_tecnico")).status_code, esperado)

    def test_hu06_segundo_tecnico_no_reasigna_solicitud_ya_tomada(self):
        registro = self.solicitud()
        url = reverse("asignarme_requerimiento", args=[registro.pk])
        self.client.force_login(self.tecnico)
        self.assertEqual(self.client.get(url).status_code, 403)
        self.assertEqual(self.client.post(url).status_code, 302)
        self.client.force_login(self.segundo)
        self.assertEqual(self.client.post(url).status_code, 302)
        registro.refresh_from_db()
        self.assertEqual(registro.responsable, self.tecnico)
        self.assertEqual(registro.estado.nombre, "Asignado")
        self.assertEqual(registro.historial.count(), 1)

    def test_hu07_transiciones_validas_solucion_e_historial(self):
        registro = self.solicitud()
        self.client.force_login(self.tecnico)
        for ruta, datos, estado in [
            ("asignarme_requerimiento", {}, "Asignado"),
            ("iniciar_atencion", {}, "En proceso"),
            ("resolver_requerimiento", {"solucion": "Se reemplazó cable de video"}, "Resuelto"),
            ("cerrar_requerimiento", {}, "Cerrado"),
        ]:
            self.assertEqual(self.client.post(reverse(ruta, args=[registro.pk]), datos).status_code, 302)
            registro.refresh_from_db()
            self.assertEqual(registro.estado.nombre, estado)
        self.assertEqual(registro.solucion, "Se reemplazó cable de video")
        self.assertIsNotNone(registro.fecha_resolucion)
        self.assertEqual(registro.historial.count(), 4)

    def test_hu07_transicion_fuera_de_orden_no_modifica_estado(self):
        registro = self.solicitud(responsable=self.tecnico)
        self.client.force_login(self.tecnico)
        self.client.post(reverse("cerrar_requerimiento", args=[registro.pk]))
        registro.refresh_from_db()
        self.assertEqual(registro.estado.nombre, "Pendiente")
        self.assertFalse(registro.historial.exists())

    def test_hu08_alta_articulo_y_codigo_duplicado_rechazado(self):
        self.client.force_login(self.admin)
        categoria = CategoriaArticulo.objects.create(nombre="Informática de prueba")
        datos = {"nombre": "Mouse de prueba", "codigo": "TRAZA-MOUSE", "descripcion": "Mouse USB",
                 "categoria": categoria.pk, "stock_minimo": 2, "activo": "on"}
        self.assertEqual(self.client.post(reverse("inventario:crear_articulo"), datos).status_code, 302)
        self.assertEqual(Articulo.objects.filter(codigo=datos["codigo"]).count(), 1)
        self.assertEqual(self.client.post(reverse("inventario:crear_articulo"), datos).status_code, 200)
        self.assertEqual(Articulo.objects.filter(codigo=datos["codigo"]).count(), 1)

    def test_hu17_pdf_real_respeta_fecha_y_ubicacion(self):
        self.solicitud(titulo="Solicitud visible", descripcion="REQ-VISIBLE-UNICA")
        anexo = Anexo.objects.create(nombre="Ubicación B")
        self.solicitud(titulo="Otra ubicación", descripcion="REQ-OTRA-UBICACION", anexo=anexo)
        antigua = self.solicitud(titulo="Solicitud antigua", descripcion="REQ-FUERA-DE-FECHA")
        Requerimiento.objects.filter(pk=antigua.pk).update(fecha_solicitud=timezone.now()-timedelta(days=90))
        self.client.force_login(self.admin)
        respuesta = self.client.get(reverse("reporte_pdf_detallado"), {
            "desde": timezone.localdate()-timedelta(days=1), "hasta": timezone.localdate(), "ubicacion": self.anexo.pk,
        })
        self.assertEqual(respuesta.status_code, 200)
        self.assertEqual(respuesta["Content-Type"], "application/pdf")
        self.assertTrue(respuesta.content.startswith(b"%PDF-"))
        texto = "\n".join(p.extract_text() for p in PdfReader(BytesIO(respuesta.content)).pages)
        self.assertIn("REQ-VISIBLE-UNICA", texto)
        self.assertNotIn("REQ-OTRA-UBICACION", texto)
        self.assertNotIn("REQ-FUERA-DE-FECHA", texto)

    def test_hu17_pdf_farmacia_rechaza_funcionario_y_anonimo(self):
        url = reverse("farmacia:reportes")
        self.assertEqual(self.client.get(url, {"pdf": "detallado"}).status_code, 302)
        self.client.force_login(self.funcionario)
        self.assertEqual(self.client.get(url, {"pdf": "detallado"}).status_code, 403)
