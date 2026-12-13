from django.contrib.auth.models import Group
from django.test import TestCase, TransactionTestCase
from unittest.mock import patch
from django.urls import reverse

from inventario.models import Articulo, CategoriaArticulo
from organizacion.models import Anexo, Departamento
from .models import Usuario


class CatalogosAdministracionTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.admin = Usuario.objects.create_user(
            email="admin-catalogos@example.com", password="prueba",
            nombres="Admin", apellido_paterno="Prueba",
        )
        cls.admin.groups.add(Group.objects.get_or_create(name="Administrador")[0])
        cls.normal = Usuario.objects.create_user(
            email="normal-catalogos@example.com", password="prueba",
            nombres="Normal", apellido_paterno="Prueba",
        )

    def setUp(self):
        self.client.force_login(self.admin)

    def url(self, tipo, accion="lista", pk=None):
        return reverse(f"usuarios:{accion}_{tipo}", args=[pk] if pk else [])

    def test_crud_de_los_tres_catalogos(self):
        casos = [
            ("categorias", CategoriaArticulo, {}),
            ("departamentos", Departamento, {}),
            ("ubicaciones", Anexo, {"tipo": "ANEXO"}),
        ]
        for tipo, modelo, extra in casos:
            with self.subTest(tipo=tipo):
                datos = {"nombre": "Nuevo registro", "descripcion": "Prueba", "activo": "on", **extra}
                self.assertEqual(self.client.post(self.url(tipo, "crear"), datos).status_code, 302)
                registro = modelo.objects.get(nombre="Nuevo registro")
                datos["nombre"] = "Registro editado"
                self.assertEqual(self.client.post(self.url(tipo, "editar", registro.pk), datos).status_code, 302)
                registro.refresh_from_db()
                self.assertEqual(registro.nombre, "Registro editado")
                self.assertEqual(self.client.get(self.url(tipo, "eliminar", registro.pk)).status_code, 200)
                self.assertTrue(modelo.objects.filter(pk=registro.pk).exists())
                self.client.post(self.url(tipo, "eliminar", registro.pk))
                self.assertFalse(modelo.objects.filter(pk=registro.pk).exists())

    def test_desactivar_categoria_en_uso_y_reactivar(self):
        categoria = CategoriaArticulo.objects.create(nombre="Oficina")
        articulo = Articulo.objects.create(nombre="Papel", categoria=categoria)
        self.client.post(self.url("categorias", "eliminar", categoria.pk))
        categoria.refresh_from_db()
        self.assertFalse(categoria.activo)
        self.assertTrue(Articulo.objects.filter(pk=articulo.pk).exists())
        self.client.post(self.url("categorias", "reactivar", categoria.pk))
        categoria.refresh_from_db()
        self.assertTrue(categoria.activo)

    def test_desactivar_conserva_departamento_y_ubicacion_de_usuario(self):
        for tipo, modelo, campo in [("departamentos", Departamento, "departamento"), ("ubicaciones", Anexo, "anexo")]:
            with self.subTest(tipo=tipo):
                registro = modelo.objects.create(nombre="En uso")
                setattr(self.normal, campo, registro)
                self.normal.save()
                self.client.post(self.url(tipo, "eliminar", registro.pk))
                registro.refresh_from_db()
                self.normal.refresh_from_db()
                self.assertFalse(registro.activo)
                self.assertEqual(getattr(self.normal, campo + "_id"), registro.pk)

    def test_filtros_y_nombres_duplicados(self):
        for tipo, modelo, extra in [("categorias", CategoriaArticulo, {}), ("departamentos", Departamento, {}), ("ubicaciones", Anexo, {"tipo": "ANEXO"})]:
            with self.subTest(tipo=tipo):
                modelo.objects.create(nombre="Archivo", activo=False)
                modelo.objects.create(nombre="Recepción")
                cantidad = modelo.objects.count()
                respuesta = self.client.get(self.url(tipo), {"q": "Archivo", "estado": "inactivo"})
                self.assertContains(respuesta, "Archivo")
                self.assertNotContains(respuesta, "Recepción")
                respuesta = self.client.post(self.url(tipo, "crear"), {"nombre": " archivo ", "activo": "on", **extra})
                self.assertEqual(respuesta.status_code, 200)
                self.assertEqual(modelo.objects.count(), cantidad)

    def test_ubicacion_con_stock_conserva_saldos(self):
        from inventario.models import StockAnexo
        categoria = CategoriaArticulo.objects.create(nombre="Prueba stock")
        articulo = Articulo.objects.create(nombre="Teclado", categoria=categoria)
        ubicacion = Anexo.objects.create(nombre="Bodega de prueba")
        stock = StockAnexo.objects.create(articulo=articulo, anexo=ubicacion, cantidad=20)
        self.client.post(self.url("ubicaciones", "eliminar", ubicacion.pk))
        ubicacion.refresh_from_db()
        stock.refresh_from_db()
        self.assertFalse(ubicacion.activo)
        self.assertEqual(stock.cantidad, 20)

    def test_relacion_uno_a_uno_se_muestra_como_registro_en_uso(self):
        from farmacia.models import ConfiguracionFarmacia
        ubicacion = ConfiguracionFarmacia.objects.get(pk=1).bodega_central
        respuesta = self.client.get(self.url("ubicaciones", "eliminar", ubicacion.pk))
        self.assertContains(respuesta, "Confirmar desactivación")

    def test_solo_administradores_y_sin_cambios_por_get(self):
        registro = Departamento.objects.create(nombre="Prueba")
        url = self.url("departamentos", "reactivar", registro.pk)
        self.assertEqual(self.client.get(url).status_code, 405)
        self.client.force_login(self.normal)
        for accion in ("lista", "crear", "editar", "eliminar", "reactivar"):
            destino = self.url("departamentos", accion, registro.pk if accion in ("editar", "eliminar", "reactivar") else None)
            respuesta = self.client.post(destino) if accion == "reactivar" else self.client.get(destino)
            self.assertEqual(respuesta.status_code, 403)

    def test_pestanas_en_administracion_y_usuarios(self):
        for destino in ("usuarios:administracion", "usuarios:lista_usuarios"):
            respuesta = self.client.get(reverse(destino))
            for tipo in ("categorias", "departamentos", "ubicaciones"):
                self.assertContains(respuesta, self.url(tipo))
            self.assertContains(respuesta, reverse("usuarios:historial_administracion"))

    def test_historial_tiene_pestana_activa_y_navegacion(self):
        url = reverse("usuarios:historial_administracion")
        respuesta = self.client.get(url)
        self.assertContains(respuesta, f'<a href="{url}" aria-current="page">Historial administrativo</a>', html=True)
        for tipo in ("categorias", "departamentos", "ubicaciones"):
            self.assertContains(respuesta, self.url(tipo))
        self.client.force_login(self.normal)
        self.assertEqual(self.client.get(url).status_code, 403)


class CatalogosAtomicidadTests(TransactionTestCase):
    def test_error_de_auditoria_no_guarda_categoria(self):
        usuario = Usuario.objects.create_user(email="atomicidad@example.com", is_superuser=True)
        self.client.force_login(usuario)
        with patch("core.auditoria.EventoAuditoria.objects.create", side_effect=RuntimeError("Sin auditoría")):
            with self.assertRaises(RuntimeError):
                self.client.post(reverse("usuarios:crear_categorias"), {"nombre": "No guardar"})
        self.assertFalse(CategoriaArticulo.objects.filter(nombre="No guardar").exists())
