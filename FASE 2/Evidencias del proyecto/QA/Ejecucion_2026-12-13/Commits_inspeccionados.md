# Diffs consultados para la matriz

La inspección se limita a los archivos y símbolos funcionales indicados; no es una auditoría completa de cada commit. La fecha es la del commit, no la de ejecución de las pruebas.

## a89003e

- Commit: [a89003e8464ba5a19f870f62d266090bf6630b6b](https://github.com/carlosMoya25/CESFAM-SAN-PEDRO/commit/a89003e8464ba5a19f870f62d266090bf6630b6b).
- Asunto y fecha: creacion, autenticacion roles y gestion minima de requerimientos TI — 2026-09-20T01:56:43-03:00
- Archivos consultados: `usuarios/utils.py`, `config/urls.py`, `requerimientos/views.py`.
- SHA-256 del diff consultado: `186b200a29305eb0909ba25a67afcdc9d3d4c2f983d1de122d9121bf8737ea81`.
- Símbolos añadidos en el diff: `agregar_observacion`, `asignarme_requerimiento`, `cerrar_requerimiento`, `crear_requerimiento`, `detalle_requerimiento`, `detalle_tecnico`, `es_administrador`, `es_tecnico`, `iniciar_atencion`, `mis_requerimientos`, `panel_tecnico`, `resolver_requerimiento`, `tiene_rol`.

## 59b8cb6

- Commit: [59b8cb66db4c656353d96dbdfc0850f9ea66a481](https://github.com/carlosMoya25/CESFAM-SAN-PEDRO/commit/59b8cb66db4c656353d96dbdfc0850f9ea66a481).
- Asunto y fecha: Avance sistema CESFAM: requerimientos, inventario e interfaz — 2026-09-23T00:43:28-03:00
- Archivos consultados: `inventario/views.py`, `inventario/forms.py`, `inventario/services.py`.
- SHA-256 del diff consultado: `40a6648519de47802b49ce082d1a2732021b7d7b34d62bc37aed7ce83860912b`.
- Símbolos añadidos en el diff: `AjusteInventarioForm`, `ArticuloForm`, `CategoriaArticuloForm`, `EntradaInventarioForm`, `RecursoRequerimientoForm`, `SalidaInventarioForm`, `TransferenciaInventarioForm`, `ajuste_inventario`, `articulos`, `categorias`, `crear_articulo`, `crear_categoria`, `editar_articulo`, `editar_categoria`, `entrada_inventario`, `historial_movimientos`, `obtener_tipo_movimiento`, `panel_inventario`, `registrar_ajuste`, `registrar_entrada`, `registrar_recurso_requerimiento`, `registrar_salida`, `registrar_transferencia`, `salida_inventario`, `transferencia_inventario`, `validar_acceso_inventario`.

## fab7b44

- Commit: [fab7b440e49fe244c7e120495df3af453731b113](https://github.com/carlosMoya25/CESFAM-SAN-PEDRO/commit/fab7b440e49fe244c7e120495df3af453731b113).
- Asunto y fecha: modulo requerimientos completo — 2026-10-15T00:17:45-03:00
- Archivos consultados: `farmacia/forms.py`, `farmacia/models.py`, `farmacia/services.py`.
- SHA-256 del diff consultado: `600222311195e433dee76a0d9bb14b9f3fb9b90d765c977d06ea21a7161a1b62`.
- Símbolos añadidos en el diff: `DetalleMovimientoFarmacia`, `IngresoMedicamentoForm`, `LoteMedicamento`, `Medicamento`, `MedicamentoForm`, `MovimientoFarmacia`, `StockLote`, `registrar_entrada_medicamento`.

## 035cd8f

- Commit: [035cd8fb62e0c96a04ca35bc4778dd8d81988f4c](https://github.com/carlosMoya25/CESFAM-SAN-PEDRO/commit/035cd8fb62e0c96a04ca35bc4778dd8d81988f4c).
- Asunto y fecha: Gestion de inventario, registro de articulos, movimientos, consultas — 2026-10-22T14:10:06-03:00
- Archivos consultados: `inventario/views.py`, `inventario/forms.py`, `inventario/services.py`, `farmacia/registro.py`, `farmacia/services.py`, `farmacia/tests.py`.
- SHA-256 del diff consultado: `d04b48361bdde40166019bbb1d4e74d1708665755f4dc4cd57095d77d7bb39a1`.
- Símbolos añadidos en el diff: `AjusteInventarioForm`, `EntradaInventarioForm`, `EntradaLotesExistentesTests`, `FiltrosFarmaciaTests`, `MovimientoFormMixin`, `PermisosFarmaciaTests`, `RegistroMedicamentoForm`, `SalidaInventarioForm`, `TransferenciaInventarioForm`, `ajuste_inventario`, `contexto_stock`, `historial_movimientos`, `registrar_entrada_lote`, `registrar_movimiento`, `registrar_traslado_bodega`, `validar_articulo_general`.

## cb974eb

- Commit: [cb974eb48a2ec6a633efadb7b8ba88f172302077](https://github.com/carlosMoya25/CESFAM-SAN-PEDRO/commit/cb974eb48a2ec6a633efadb7b8ba88f172302077).
- Asunto y fecha: Farmacia: registrar entregas a pacientes — 2026-11-04T18:09:54-03:00
- Archivos consultados: `farmacia/services.py`, `farmacia/forms.py`, `farmacia/tests.py`.
- SHA-256 del diff consultado: `f20b479cdf897b672744f027916366f01af2a508b395a1dc38ee97b4d2513658`.
- Símbolos añadidos en el diff: `SalidaFarmaciaForm`, `SalidasFarmaciaTests`, `registrar_salida_farmacia`.

## e2d6bf8

- Commit: [e2d6bf824ba085b915ef138bd71131f072633521](https://github.com/carlosMoya25/CESFAM-SAN-PEDRO/commit/e2d6bf824ba085b915ef138bd71131f072633521).
- Asunto y fecha: Farmacia: filtrar historial por responsable — 2026-11-12T19:19:25-03:00
- Archivos consultados: `farmacia/filters.py`, `farmacia/tests.py`.
- SHA-256 del diff consultado: `a0205935eb9d6268281e011fc76e47b872fbd4213d4455183302207205a2a080`.
- Símbolos añadidos en el diff: Cambios dentro de funciones existentes; ver el diff enlazado.

## 9f9029a

- Commit: [9f9029a7ca9d79d7eb7884ab7f3aa2ca15e5f1f8](https://github.com/carlosMoya25/CESFAM-SAN-PEDRO/commit/9f9029a7ca9d79d7eb7884ab7f3aa2ca15e5f1f8).
- Asunto y fecha: Actualiza SIGRI e incorpora manual de usuario — 2026-12-05T00:30:53-03:00
- Archivos consultados: `farmacia/filters.py`, `farmacia/tests.py`.
- SHA-256 del diff consultado: `a0205935eb9d6268281e011fc76e47b872fbd4213d4455183302207205a2a080`.
- Símbolos añadidos en el diff: Cambios dentro de funciones existentes; ver el diff enlazado.

## 143d0c5

- Commit: [143d0c5d39f44c9d68f02bea9719b5398a44c1f0](https://github.com/carlosMoya25/CESFAM-SAN-PEDRO/commit/143d0c5d39f44c9d68f02bea9719b5398a44c1f0).
- Asunto y fecha: Actualización SIGRI Fase 2 - Reportes y documentación — 2026-11-13T12:57:35-03:00
- Archivos consultados: `core/pdf_views.py`, `core/pdf_utils.py`, `core/reportes.py`.
- SHA-256 del diff consultado: `0bde2e4e39a26168fea01cfe90127984eafab8a6fa998d72c2251617f2cf5aa6`.
- Símbolos añadidos en el diff: `_contexto_informe`, `_filtrar_por_fecha`, `_resolver_recursos`, `datos_farmacia`, `datos_insumos`, `datos_requerimientos`, `rango_por_defecto`, `render_pdf`, `reporte_pdf_apartado`, `reporte_pdf_detallado`, `reporte_pdf_resumen`, `serie_semanal`.

## 45f734e

- Commit: [45f734e5dbc5c74d210f65bb9c3e2bc068b6ea4a](https://github.com/carlosMoya25/CESFAM-SAN-PEDRO/commit/45f734e5dbc5c74d210f65bb9c3e2bc068b6ea4a).
- Asunto y fecha: Actualiza administración y reorganiza evidencias del proyecto — 2026-12-13T15:07:20-03:00
- Archivos consultados: `config/settings.py`.
- SHA-256 del diff consultado: `e7721afe297e802c63edfd03dd2c7c6b2e5d9a971d01e4aac989291a5ba69430`.
- Símbolos añadidos en el diff: Cambios dentro de funciones existentes; ver el diff enlazado.

## Correcciones respecto de la matriz anterior

- HU-02 a HU-07: el commit `a89003e` sí incorpora las vistas de requerimientos; `fab7b44` no modifica `requerimientos/views.py` y no basta como evidencia de esas historias.
- HU-08 a HU-10: `59b8cb6` incorpora los formularios, servicios y vistas de inventario; `035cd8f` añade validación, separación de Farmacia y mejoras de consulta.
- HU-11 y HU-12: `fab7b44` incorpora el alta y la entrada inicial de Farmacia; `027447b` no es la evidencia de origen apropiada. `035cd8f` incorpora el flujo de recepción y traslado actual.
- HU-14: `e2d6bf8` añade el filtro por responsable. La prueba se retiró en `3555e61` y se recuperó en `9f9029a`; se ejecuta la versión actual, no la histórica.
- HU-01: `45f734e` deja el bloqueo en 3 intentos y 15 minutos. El criterio original del backlog indica 2 intentos y 1 minuto; se conserva como antecedente y no se da por validado sin señalar el cambio.
