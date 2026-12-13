from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db import transaction
from django.db.models import Q
from django.db.models.deletion import ProtectedError
from django.http import HttpResponseForbidden, HttpResponseNotAllowed
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.views.decorators.http import require_http_methods

from core.auditoria import marcar_formulario
from inventario.forms import CategoriaArticuloForm
from inventario.models import CategoriaArticulo
from organizacion.forms import DepartamentoForm, UbicacionInventarioForm
from organizacion.models import Anexo, Departamento
from .utils import es_administrador


CATALOGOS = {
    "categorias": (CategoriaArticulo, CategoriaArticuloForm, "Categorías", "categoría"),
    "departamentos": (Departamento, DepartamentoForm, "Departamentos", "departamento"),
    "ubicaciones": (Anexo, UbicacionInventarioForm, "Ubicaciones", "ubicación"),
}


def registro_en_uso(registro):
    return any(
        relacion.related_model._base_manager.filter(**{relacion.field.name: registro}).exists()
        for relacion in registro._meta.related_objects
    )


@login_required
@require_http_methods(["GET", "POST"])
def catalogo(request, tipo, accion="lista", pk=None):
    if not es_administrador(request.user):
        return HttpResponseForbidden("Solo Administración puede gestionar estos registros.")
    if accion == "reactivar" and request.method != "POST":
        return HttpResponseNotAllowed(["POST"])
    if accion == "lista" and request.method != "GET":
        return HttpResponseNotAllowed(["GET"])

    modelo, formulario, titulo, singular = CATALOGOS[tipo]
    lista_url = reverse(f"usuarios:lista_{tipo}")
    contexto = {"tipo": tipo, "titulo": titulo, "singular": singular, "lista_url": lista_url,
                "crear_url": reverse(f"usuarios:crear_{tipo}")}

    if accion == "lista":
        busqueda = request.GET.get("q", "").strip()
        estado = request.GET.get("estado", "")
        registros = modelo.objects.order_by("nombre", "pk")
        if busqueda:
            campo = "direccion" if tipo == "ubicaciones" else "descripcion"
            registros = registros.filter(Q(nombre__icontains=busqueda) | Q(**{campo + "__icontains": busqueda}))
        if estado in ("activo", "inactivo"):
            registros = registros.filter(activo=estado == "activo")
        pagina = Paginator(registros, 20).get_page(request.GET.get("page"))
        filas = [{"registro": registro,
                  "editar_url": reverse(f"usuarios:editar_{tipo}", args=[registro.pk]),
                  "eliminar_url": reverse(f"usuarios:eliminar_{tipo}", args=[registro.pk]),
                  "reactivar_url": reverse(f"usuarios:reactivar_{tipo}", args=[registro.pk])}
                 for registro in pagina]
        contexto.update(filas=filas, pagina=pagina, busqueda=busqueda, estado=estado)
        return render(request, "usuarios/administracion/catalogos/lista.html", contexto)

    registro = get_object_or_404(modelo, pk=pk) if pk else None
    contexto["registro"] = registro
    if accion in ("eliminar", "reactivar"):
        if request.method == "POST":
            with transaction.atomic():
                registro = get_object_or_404(modelo.objects.select_for_update(), pk=pk)
                if accion == "reactivar":
                    registro.activo = True
                    registro.save(update_fields=["activo", "updated_at"])
                    mensaje = "Registro reactivado correctamente."
                elif registro_en_uso(registro):
                    registro.activo = False
                    registro.save(update_fields=["activo", "updated_at"])
                    mensaje = "Registro desactivado: se conservaron sus datos e historial asociados."
                else:
                    try:
                        with transaction.atomic():
                            registro.delete()
                        mensaje = "Registro eliminado correctamente."
                    except ProtectedError:
                        registro.activo = False
                        registro.save(update_fields=["activo", "updated_at"])
                        mensaje = "Registro desactivado porque está en uso."
            messages.success(request, mensaje)
            return redirect(lista_url)
        contexto["en_uso"] = registro_en_uso(registro)
        return render(request, "usuarios/administracion/catalogos/eliminar.html", contexto)

    form = formulario(request.POST if request.method == "POST" else None, instance=registro)
    form.fields.pop("activo", None)
    if request.method == "POST" and form.is_valid():
        with transaction.atomic():
            form.save()
        messages.success(request, "Registro guardado correctamente.")
        return redirect(lista_url)
    marcar_formulario(form)
    contexto.update(form=form, editando=registro is not None)
    return render(request, "usuarios/administracion/catalogos/formulario.html", contexto)
