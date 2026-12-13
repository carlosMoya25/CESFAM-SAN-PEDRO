from django.urls import path

from . import views, clave_views, catalogos_views
from .desvinculacion_views import desvincular_usuario


app_name = "usuarios"


urlpatterns = [
    path("administracion/usuarios/<int:pk>/desvincular/", desvincular_usuario, name="desvincular_usuario"),
    path("mi-cuenta/clave/", clave_views.cambiar_clave, name="cambiar_clave"),
    path("administracion/usuarios/<int:pk>/clave/", clave_views.restablecer_clave, name="restablecer_clave"),

    # ======================================================
    # ADMINISTRACIÓN
    # ======================================================

    path(
        "administracion/",
        views.panel_administracion,
        name="administracion",
    ),

    path(
        "administracion/usuarios/",
        views.lista_usuarios,
        name="lista_usuarios",
    ),

    path(
        "administracion/usuarios/nuevo/",
        views.crear_usuario,
        name="crear_usuario",
    ),

    path(
        "administracion/usuarios/<int:pk>/",
        views.detalle_usuario,
        name="detalle_usuario",
    ),

    path(
        "administracion/usuarios/<int:pk>/editar/",
        views.editar_usuario,
        name="editar_usuario",
    ),

    path(
        "administracion/usuarios/<int:pk>/estado/",
        views.cambiar_estado_usuario,
        name="cambiar_estado_usuario",
    ),


    # ======================================================
    # SEGURIDAD
    # ======================================================

    path(
        "seguridad/",
        views.panel_seguridad,
        name="seguridad",
    ),

    path(
        "seguridad/desbloquear/<int:pk>/",
        views.desbloquear_usuario,
        name="desbloquear_usuario",
    ),

    path(
        "administracion/historial/",
        views.historial_administracion,
        name="historial_administracion",
    ),

]

for tipo in catalogos_views.CATALOGOS:
    urlpatterns += [
        path(f"administracion/{tipo}/", catalogos_views.catalogo,
             {"tipo": tipo}, name=f"lista_{tipo}"),
        path(f"administracion/{tipo}/nuevo/", catalogos_views.catalogo,
             {"tipo": tipo, "accion": "crear"}, name=f"crear_{tipo}"),
        path(f"administracion/{tipo}/<int:pk>/editar/", catalogos_views.catalogo,
             {"tipo": tipo, "accion": "editar"}, name=f"editar_{tipo}"),
        path(f"administracion/{tipo}/<int:pk>/eliminar/", catalogos_views.catalogo,
             {"tipo": tipo, "accion": "eliminar"}, name=f"eliminar_{tipo}"),
        path(f"administracion/{tipo}/<int:pk>/reactivar/", catalogos_views.catalogo,
             {"tipo": tipo, "accion": "reactivar"}, name=f"reactivar_{tipo}"),
    ]
