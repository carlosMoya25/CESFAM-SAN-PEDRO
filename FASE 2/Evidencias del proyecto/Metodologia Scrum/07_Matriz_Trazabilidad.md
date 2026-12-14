# Matriz de trazabilidad

**SIGRI — CESFAM San Pedro | Capstone | Fase 3**
**Versión:** 2.0 · **Verificación técnica:** 13/12/2026
**Estado:** vínculos Git contrastados y pruebas ejecutadas; con defectos y alcances parciales identificados.

## Evidencia y alcance

- Código base: [`45f734e`](https://github.com/carlosMoya25/CESFAM-SAN-PEDRO/commit/45f734e5dbc5c74d210f65bb9c3e2bc068b6ea4a); se añadieron 11 pruebas en `core/test_trazabilidad.py`, aún sin commit al ejecutar esta revisión.
- Primera ejecución local (SQLite, conservada como antecedente): **331 pruebas: 330 aprobadas, 1 con error, 0 fallidas por aserción y 0 omitidas**.
- Entorno: Python 3.12.13, Django 5.2.17, SQLite en memoria, `ATOMIC_REQUESTS=True`, datos ficticios y servicios externos sin credenciales reales. Fecha/hora exacta y hashes en [Resultados.json](../QA/Ejecucion_2026-12-13/Resultados.json).
- No se accedió ni modificó la base del VPS. Esta ejecución no acredita bloqueos concurrentes de MySQL, OAuth de Google, aceptación del cliente ni la totalidad de los criterios del backlog.
- Los resultados de la tabla son de **los casos identificados**, no una declaración de que toda la historia cumple el DoD. Los IDs con asterisco conservan la normalización propuesta del backlog.

## Matriz HU → desarrollo → prueba ejecutada

| HU | Tarjeta | Commits contrastados | Implementación relacionada | Pruebas reales y resultado | Alcance / pendiente |
|---|---|---|---|---|---|
| HU-01 | [HU-01 Implementar Login](https://trello.com/c/fK3EdybJ) | [a89003e](https://github.com/carlosMoya25/CESFAM-SAN-PEDRO/commit/a89003e8464ba5a19f870f62d266090bf6630b6b), [45f734e](https://github.com/carlosMoya25/CESFAM-SAN-PEDRO/commit/45f734e5dbc5c74d210f65bb9c3e2bc068b6ea4a) | `config/settings.py`, login/logout y Axes | [2/2 aprobadas; métodos y archivos](../QA/Ejecucion_2026-12-13/Casos_trazados.md#hu-01) | Parcial: casos ejecutados aprobados; cambio de CA-04 documentado. Inactividad y Google real no ensayados. |
| RBAC | [roles y permisos](https://trello.com/c/sUTpmKzV) | [a89003e](https://github.com/carlosMoya25/CESFAM-SAN-PEDRO/commit/a89003e8464ba5a19f870f62d266090bf6630b6b), [035cd8f](https://github.com/carlosMoya25/CESFAM-SAN-PEDRO/commit/035cd8fb62e0c96a04ca35bc4778dd8d81988f4c) | `usuarios/utils.py`, decoradores de módulo | [4/4 aprobadas; métodos y archivos](../QA/Ejecucion_2026-12-13/Casos_trazados.md#rbac) | Aprobadas las rutas y roles de los casos enlazados; no acredita todas las combinaciones posibles. |
| HU-02 | [HU-02 Modulo de requerimientos](https://trello.com/c/w2AERrAP) | [a89003e](https://github.com/carlosMoya25/CESFAM-SAN-PEDRO/commit/a89003e8464ba5a19f870f62d266090bf6630b6b) | `mis_requerimientos`, `detalle_requerimiento` | [1/1 aprobadas; métodos y archivos](../QA/Ejecucion_2026-12-13/Casos_trazados.md#hu-02) | Listado propio y acceso ajeno por URL comprobados. |
| HU-03 | [HU-03 Crear un requerimiento](https://trello.com/c/dyKgnPFh) | [a89003e](https://github.com/carlosMoya25/CESFAM-SAN-PEDRO/commit/a89003e8464ba5a19f870f62d266090bf6630b6b) | `crear_requerimiento`, formulario y persistencia | [2/2 aprobadas; métodos y archivos](../QA/Ejecucion_2026-12-13/Casos_trazados.md#hu-03) | Creación válida, autoría, estado inicial e intento inválido comprobados. |
| HU-04 | [HU-04 Historial de requerimientos](https://trello.com/c/cgIgfssP) | [a89003e](https://github.com/carlosMoya25/CESFAM-SAN-PEDRO/commit/a89003e8464ba5a19f870f62d266090bf6630b6b) | `HistorialRequerimiento`, detalle propio/técnico | [2/2 aprobadas; métodos y archivos](../QA/Ejecucion_2026-12-13/Casos_trazados.md#hu-04) | Evento de creación visible y restricciones del detalle comprobados. |
| HU-05 | [HU-05- panel tecnico](https://trello.com/c/ojiY5Zoc) | [a89003e](https://github.com/carlosMoya25/CESFAM-SAN-PEDRO/commit/a89003e8464ba5a19f870f62d266090bf6630b6b) | `panel_tecnico` y permisos | [2/2 aprobadas; métodos y archivos](../QA/Ejecucion_2026-12-13/Casos_trazados.md#hu-05) | Acceso de técnico/administrador y rechazo de funcionario comprobados. |
| HU-06 | [HU-06 Autoasignar requerimiento](https://trello.com/c/K7XEdKs5) | [a89003e](https://github.com/carlosMoya25/CESFAM-SAN-PEDRO/commit/a89003e8464ba5a19f870f62d266090bf6630b6b) | `asignarme_requerimiento` y bloqueo transaccional | [2/2 aprobadas; métodos y archivos](../QA/Ejecucion_2026-12-13/Casos_trazados.md#hu-06) | Parcial: doble asignación secuencial comprobada; conflicto simultáneo con bloqueos MySQL pendiente. |
| HU-07 | [HU-07 Cambiar estado de requerimiento](https://trello.com/c/XyPJm0Al) | [a89003e](https://github.com/carlosMoya25/CESFAM-SAN-PEDRO/commit/a89003e8464ba5a19f870f62d266090bf6630b6b) | `iniciar_atencion`, `resolver_requerimiento`, `cerrar_requerimiento` | [3/3 aprobadas; métodos y archivos](../QA/Ejecucion_2026-12-13/Casos_trazados.md#hu-07) | Secuencia de estados, solución, historial y rechazo fuera de orden/rol comprobados. |
| HU-08 | [HU-08 Registrar articulos](https://trello.com/c/KDq3XS9P) | [59b8cb6](https://github.com/carlosMoya25/CESFAM-SAN-PEDRO/commit/59b8cb66db4c656353d96dbdfc0850f9ea66a481), [035cd8f](https://github.com/carlosMoya25/CESFAM-SAN-PEDRO/commit/035cd8fb62e0c96a04ca35bc4778dd8d81988f4c) | `ArticuloForm`, `crear_articulo`, catálogo | [2/2 aprobadas; métodos y archivos](../QA/Ejecucion_2026-12-13/Casos_trazados.md#hu-08) | Alta real por POST, código duplicado y catálogo comprobados. |
| HU-09 | [HU-09 Movimiento de inventario](https://trello.com/c/83OAkmIX) | [59b8cb6](https://github.com/carlosMoya25/CESFAM-SAN-PEDRO/commit/59b8cb66db4c656353d96dbdfc0850f9ea66a481), [035cd8f](https://github.com/carlosMoya25/CESFAM-SAN-PEDRO/commit/035cd8fb62e0c96a04ca35bc4778dd8d81988f4c) | `registrar_entrada`, `registrar_salida`, `registrar_transferencia` | [4/4 aprobadas; métodos y archivos](../QA/Ejecucion_2026-12-13/Casos_trazados.md#hu-09) | Parcial: movimientos y rechazo sin stock aprobados; CA de simultaneidad MySQL no ensayado. |
| HU-10 | [HU-10 consultar Stock](https://trello.com/c/cMDOSdjy) | [59b8cb6](https://github.com/carlosMoya25/CESFAM-SAN-PEDRO/commit/59b8cb66db4c656353d96dbdfc0850f9ea66a481), [035cd8f](https://github.com/carlosMoya25/CESFAM-SAN-PEDRO/commit/035cd8fb62e0c96a04ca35bc4778dd8d81988f4c) | `contexto_stock`, consulta y dashboard | [3/3 aprobadas en la repetición MySQL](../QA/Ejecucion_2026-12-13_Correccion/Resultados_por_prueba.txt) | Consulta, filtros y separación del dashboard comprobados. DT-01 cerrado en la repetición MySQL. |
| HU-11 | [HU-11 Gestión de medicamentos](https://trello.com/c/Mqh9xcl7) | [fab7b44](https://github.com/carlosMoya25/CESFAM-SAN-PEDRO/commit/fab7b440e49fe244c7e120495df3af453731b113), [035cd8f](https://github.com/carlosMoya25/CESFAM-SAN-PEDRO/commit/035cd8fb62e0c96a04ca35bc4778dd8d81988f4c) | `MedicamentoForm`, registro manual y edición | [3/3 aprobadas; métodos y archivos](../QA/Ejecucion_2026-12-13/Casos_trazados.md#hu-11) | Alta, validación de código y edición sin recepción adicional comprobadas. |
| HU-12 | [HU-12 Registro de entradas](https://trello.com/c/scWoghNd) | [fab7b44](https://github.com/carlosMoya25/CESFAM-SAN-PEDRO/commit/fab7b440e49fe244c7e120495df3af453731b113), [035cd8f](https://github.com/carlosMoya25/CESFAM-SAN-PEDRO/commit/035cd8fb62e0c96a04ca35bc4778dd8d81988f4c) | `registrar_entrada_medicamento`, recepción CSV | [4/4 aprobadas; métodos y archivos](../QA/Ejecucion_2026-12-13/Casos_trazados.md#hu-12) | Recepción, suma de existencias, trazabilidad y duplicado comprobados. Ingreso por Bodega Central, no directo al anexo. |
| HU-13 | [HU-13 Salidas y entregas de medicamentos](https://trello.com/c/qiHCpeZ2) | [cb974eb](https://github.com/carlosMoya25/CESFAM-SAN-PEDRO/commit/cb974eb48a2ec6a633efadb7b8ba88f172302077) | `registrar_salida_farmacia` y entrega | [3/3 aprobadas; métodos y archivos](../QA/Ejecucion_2026-12-13/Casos_trazados.md#hu-13) | Descuento, folio, validación de cantidad y rollback comprobados. |
| HU-14 | [HU-14 Historial independiente de Farmacia](https://trello.com/c/yZ1hTW4d) | [e2d6bf8](https://github.com/carlosMoya25/CESFAM-SAN-PEDRO/commit/e2d6bf824ba085b915ef138bd71131f072633521), [9f9029a](https://github.com/carlosMoya25/CESFAM-SAN-PEDRO/commit/9f9029a7ca9d79d7eb7884ab7f3aa2ca15e5f1f8) | `FiltrosHistorialFarmaciaForm`, historial | [4/4 aprobadas; métodos y archivos](../QA/Ejecucion_2026-12-13/Casos_trazados.md#hu-14) | Filtros por responsable, tipo, ubicación y fecha, y permisos comprobados. |
| HU-15 | [HU-15 Stock independiente por anexo](https://trello.com/c/jLSybxmL) | [fab7b44](https://github.com/carlosMoya25/CESFAM-SAN-PEDRO/commit/fab7b440e49fe244c7e120495df3af453731b113), [035cd8f](https://github.com/carlosMoya25/CESFAM-SAN-PEDRO/commit/035cd8fb62e0c96a04ca35bc4778dd8d81988f4c) | `StockLote`, `registrar_traslado_bodega` | [3/3 aprobadas; métodos y archivos](../QA/Ejecucion_2026-12-13/Casos_trazados.md#hu-15) | Saldos independientes, conservación del total y rollback del traslado comprobados. |
| HU-16* | [registrar pacientes y entrega de medicamentos](https://trello.com/c/7TQ4DS8r) | [cb974eb](https://github.com/carlosMoya25/CESFAM-SAN-PEDRO/commit/cb974eb48a2ec6a633efadb7b8ba88f172302077) | Entrega y campo opcional destinatario; sin modelo Paciente | [3/3 aprobadas; métodos y archivos](../QA/Ejecucion_2026-12-13/Casos_trazados.md#hu-16) | Parcial, brecha DT-02: se acredita entrega; no existe ficha clínica/registro de pacientes para certificar esa parte de la tarjeta. |
| HU-17* | [Reportes PDF](https://trello.com/c/mf65rdf9) | [143d0c5](https://github.com/carlosMoya25/CESFAM-SAN-PEDRO/commit/143d0c5d39f44c9d68f02bea9719b5398a44c1f0) | `reporte_pdf_detallado`, filtros y autorización por apartado | [2/2 aprobadas; métodos y archivos](../QA/Ejecucion_2026-12-13/Casos_trazados.md#hu-17) | Parcial: PDF real abierto con pypdf, filtros TI y permiso Farmacia comprobados. Sin prueba visual, Google real ni cotejo PDF/MySQL de todos los módulos. |

## Defectos, correcciones y límites de aceptación

| ID | Historias | Evidencia observada | Estado / verificación necesaria |
|---|---|---|---|
| DT-01 | HU-10 | `inventario.tests.SeparacionFarmaciaTests.test_panel_separa_saldos_y_advierte_existencias_antiguas` termina con `KeyError: total_articulos` al consultar el contexto del dashboard; no alcanza las aserciones posteriores. | Cerrado el 13/12/2026: la prueba se actualizó al contexto anidado insumos/farmacia y a la distinción entre existencias y catálogo. Método aprobado en MySQL; evidencia en la repetición QA. |
| DT-02 | HU-16* | Los casos prueban entrega con folio y destinatario opcional. `farmacia/models.py` no define una ficha clínica ni un modelo Paciente. | Alcance parcial. El equipo debe acotar la tarjeta a entregas o desarrollar/verificar el registro de pacientes; esta matriz no declara esa funcionalidad existente. |
| DT-03 | HU-01 | CA-04 original del backlog: 2 intentos/1 minuto. Código actual y prueba real: 3 intentos/15 minutos; commit `45f734e`. La respuesta de bloqueo observada es HTTP 429. | Cambio funcional identificado. Actualizar el criterio vigente en Trello/backlog sin borrar su antecedente. No se esperaron 15 minutos para ensayar el desbloqueo. |
| DT-04 | HU-06, HU-09, HU-15 | SQLite no implementa los bloqueos de fila de MySQL; la doble asignación ensayada es secuencial. | Pendiente de prueba concurrente sobre una instancia MySQL aislada. |
| DT-05 | HU-17* | Se abrió un PDF real con pypdf y se verificaron fechas/ubicación de solicitudes TI y rechazo de acceso al PDF de Farmacia. | No acredita revisión visual multipágina, todos los módulos ni un listado completo de lotes vigentes; el PDF de Farmacia actual lista alertas y vencidos. |

## Repetición QA después de corregir los errores — 13/12/2026

Se reprodujeron los **11 errores históricos** sobre MySQL temporal antes de corregirlos (331 casos, 320 aprobados y 11 errores). Tras corregir el bloqueo reentrante de respaldos y dos contratos de prueba, la ejecución final dio **332/332 aprobados, sin errores ni omisiones**, con cobertura de sentencias **89,54 %**. La evidencia SQLite anterior se conserva y no se presenta como el resultado final de esta corrección.

- [Resumen final](../QA/Ejecucion_2026-12-13_Correccion/Resumen_QA.txt).
- [Resolución individual de los 11 errores](../QA/Ejecucion_2026-12-13_Correccion/Resolucion_errores.md).
- [Entorno, resultados y hashes](../QA/Ejecucion_2026-12-13_Correccion/Entorno_y_resultado.json).

DT-01 queda cerrado. DT-02, DT-03 y DT-05 mantienen sus alcances documentados. Respecto de DT-04, ahora se probó exclusión del programador de respaldos entre **dos conexiones MySQL independientes**; esto no valida concurrencia de autoasignación TI ni movimientos de stock. No se probó contra el VPS.

## Cómo reproducir y consultar la evidencia inicial de trazabilidad

Desde la raíz del proyecto, con las dependencias instaladas:

```bash
.venv/bin/python "FASE 2/Evidencias del proyecto/QA/Ejecucion_2026-12-13/ejecutar_trazabilidad.py"
```

El ejecutor ignora `.env`, crea una base SQLite de pruebas y directorios temporales, y no utiliza credenciales reales. El código de salida depende del estado actual del código. Al repetir después de las correcciones, omite la prueba exclusiva de conexiones MySQL porque utiliza SQLite. Conservar primero los archivos de resultados históricos; el comando regenera los JSON/TXT de esta carpeta. Para reproducir la suite final sin omisiones, seguir Repetir_medicion.txt de la carpeta QA de corrección MySQL.

- [Casos y métodos enlazados por historia](../QA/Ejecucion_2026-12-13/Casos_trazados.md).
- [Resultado individual de las 331 pruebas](../QA/Ejecucion_2026-12-13/Resultados_por_prueba.txt).
- [Resultado estructurado, entorno, errores y hashes](../QA/Ejecucion_2026-12-13/Resultados.json).
- [Commits, archivos consultados y corrección de referencias](../QA/Ejecucion_2026-12-13/Commits_inspeccionados.md).
- [Backlog original y sus criterios](02_Product_Backlog.md).
- [Registro de evidencias](08_Registro_Evidencias_Reconstruidas.md).

La evidencia QA del 05/12/2026 conserva su fecha y ambiente propios. No se reemplaza ni se atribuyen a esa ejecución los resultados nuevos del 13/12/2026.
