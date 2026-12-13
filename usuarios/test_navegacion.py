from django.contrib.auth.models import Group
from django.template.loader import render_to_string
from django.test import RequestFactory, TestCase
from django.urls import reverse

from .context_processors import permisos_modulos
from .models import Usuario


class MenuTecnicoTests(TestCase):
    def test_enlaces_tecnicos_aparecen_una_sola_vez_segun_roles(self):
        usuario = Usuario.objects.create_user(
            email="menu@example.com", password="clave-prueba",
            nombres="Prueba", apellido_paterno="Menú",
        )
        casos = [
            (["Administrador", "Técnico TI"], False, 1),
            (["Administrador"], False, 1),
            (["Técnico TI"], False, 1),
            ([], False, 0),
            ([], True, 1),
        ]
        for roles, superusuario, cantidad in casos:
            with self.subTest(roles=roles, superusuario=superusuario):
                usuario.groups.set([Group.objects.get_or_create(name=rol)[0] for rol in roles])
                usuario.is_superuser = superusuario
                request = RequestFactory().get("/")
                request.user = usuario
                html = render_to_string("base.html", {
                    "user": usuario, "request": request, **permisos_modulos(request),
                })
                for destino in ("panel_tecnico", "panel_reportes_ti"):
                    self.assertEqual(html.count(f'href="{reverse(destino)}"'), cantidad)
