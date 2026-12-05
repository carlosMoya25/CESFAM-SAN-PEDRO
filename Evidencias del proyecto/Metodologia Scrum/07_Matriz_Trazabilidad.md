# Matriz de trazabilidad

**SIGRI — CESFAM San Pedro | Capstone | Fase 3**  
**Versión:** 1.0 propuesta · **Fecha de consolidación:** 05/12/2026  
**Estado:** reconstrucción documental pendiente de validación del equipo.

## Matriz HU → desarrollo → prueba

Los vínculos Git son candidatos por afinidad funcional del mensaje y archivos del historial. No se han inspeccionado los diffs completos ni ejecutado pruebas. Los casos QA indicados son propuestas de verificación, no IDs de pruebas ejecutadas.

| HU | Tarjeta | Commit candidato | Área de código a revisar | Prueba propuesta | Resultado |
|---  |---     | ---              |---                       |---                |---       |
| HU-01 | [HU-01 Implementar Login](https://trello.com/c/fK3EdybJ) | [a89003e](https://github.com/carlosMoya25/CESFAM-SAN-PEDRO/commit/a89003e8464ba5a19f870f62d266090bf6630b6b) | `usuarios/` | Login válido, inválido y bloqueo | No verificado |
| RBAC | [roles y permisos](https://trello.com/c/sUTpmKzV) | [a89003e](https://github.com/carlosMoya25/CESFAM-SAN-PEDRO/commit/a89003e8464ba5a19f870f62d266090bf6630b6b) | `usuarios/` | Acceso autorizado y denegado por rol | No verificado |
| HU-02 | [HU-02 Modulo de requerimientos](https://trello.com/c/w2AERrAP) | [fab7b44](https://github.com/carlosMoya25/CESFAM-SAN-PEDRO/commit/fab7b440e49fe244c7e120495df3af453731b113) | `requerimientos/` | Consulta propia y rechazo de URL ajena | No verificado |
| HU-03 | [HU-03 Crear un requerimiento](https://trello.com/c/dyKgnPFh) | [fab7b44](https://github.com/carlosMoya25/CESFAM-SAN-PEDRO/commit/fab7b440e49fe244c7e120495df3af453731b113) | `requerimientos/` | Creación y persistencia con usuario | No verificado |
| HU-04 | [HU-04 Historial de requerimientos](https://trello.com/c/cgIgfssP) | [fab7b44](https://github.com/carlosMoya25/CESFAM-SAN-PEDRO/commit/fab7b440e49fe244c7e120495df3af453731b113) | `requerimientos/` | Historial y acceso restringido | No verificado |
| HU-05 | [HU-05- panel tecnico](https://trello.com/c/ojiY5Zoc) | [fab7b44](https://github.com/carlosMoya25/CESFAM-SAN-PEDRO/commit/fab7b440e49fe244c7e120495df3af453731b113) | `requerimientos/` | Panel visible solo a técnico autorizado | No verificado |
| HU-06 | [HU-06 Autoasignar requerimiento](https://trello.com/c/K7XEdKs5) | [fab7b44](https://github.com/carlosMoya25/CESFAM-SAN-PEDRO/commit/fab7b440e49fe244c7e120495df3af453731b113) | `requerimientos/` | Autoasignación y conflicto concurrente | No verificado |
| HU-07 | [HU-07 Cambiar estado de requerimiento](https://trello.com/c/XyPJm0Al) | [fab7b44](https://github.com/carlosMoya25/CESFAM-SAN-PEDRO/commit/fab7b440e49fe244c7e120495df3af453731b113) | `requerimientos/` | Cambio permitido y registro histórico | No verificado |
| HU-08 | [HU-08 Registrar articulos](https://trello.com/c/KDq3XS9P) | [035cd8f](https://github.com/carlosMoya25/CESFAM-SAN-PEDRO/commit/035cd8fb62e0c96a04ca35bc4778dd8d81988f4c) | `inventario/` | Alta y validación de artículo | No verificado |
| HU-09 | [HU-09 Movimiento de inventario](https://trello.com/c/83OAkmIX) | [035cd8f](https://github.com/carlosMoya25/CESFAM-SAN-PEDRO/commit/035cd8fb62e0c96a04ca35bc4778dd8d81988f4c) | `inventario/` | Entrada/salida y rechazo sin stock | No verificado |
| HU-10 | [HU-10 consultar Stock](https://trello.com/c/cMDOSdjy) | [035cd8f](https://github.com/carlosMoya25/CESFAM-SAN-PEDRO/commit/035cd8fb62e0c96a04ca35bc4778dd8d81988f4c) | `inventario/` | Consulta por anexo sin modificar stock | No verificado |
| HU-11 | [HU-11 Gestión de medicamentos](https://trello.com/c/Mqh9xcl7) | [027447b](https://github.com/carlosMoya25/CESFAM-SAN-PEDRO/commit/027447b8a4f81f1f50c489deeb5f3038fcf28cf3) | `farmacia/` | Alta/edición y asociación a artículo | No verificado |
| HU-12 | [HU-12 Registro de entradas](https://trello.com/c/scWoghNd) | [027447b](https://github.com/carlosMoya25/CESFAM-SAN-PEDRO/commit/027447b8a4f81f1f50c489deeb5f3038fcf28cf3) | `farmacia/` | Entrada y actualización de existencias | No verificado |
| HU-13 | [HU-13 Salidas y entregas de medicamentos](https://trello.com/c/qiHCpeZ2) | [cb974eb](https://github.com/carlosMoya25/CESFAM-SAN-PEDRO/commit/cb974eb48a2ec6a633efadb7b8ba88f172302077) | `farmacia/` | Salida y reversión ante error | No verificado |
| HU-14 | [HU-14 Historial independiente de Farmacia](https://trello.com/c/yZ1hTW4d) | [e2d6bf8](https://github.com/carlosMoya25/CESFAM-SAN-PEDRO/commit/e2d6bf824ba085b915ef138bd71131f072633521) | `farmacia/` | Filtro por responsable y permisos | No verificado |
| HU-15 | [HU-15 Stock independiente por anexo](https://trello.com/c/jLSybxmL) | [027447b](https://github.com/carlosMoya25/CESFAM-SAN-PEDRO/commit/027447b8a4f81f1f50c489deeb5f3038fcf28cf3) | `farmacia/` | Traslado y stock independiente | No verificado |
| HU-16* | [registrar pacientes y entrega de medicamentos](https://trello.com/c/7TQ4DS8r) | [cb974eb](https://github.com/carlosMoya25/CESFAM-SAN-PEDRO/commit/cb974eb48a2ec6a633efadb7b8ba88f172302077) | `farmacia/` | Entrega a paciente y atomicidad | No verificado |
| HU-17* | [Reportes PDF](https://trello.com/c/mf65rdf9) | [143d0c5](https://github.com/carlosMoya25/CESFAM-SAN-PEDRO/commit/143d0c5d39f44c9d68f02bea9719b5398a44c1f0) | `core/ y reportes de módulos` | PDF filtrado y autorización | No verificado |

## Cierre de trazabilidad

Para cada CA del [backlog](02_Product_Backlog.md), agregar identificador de prueba real, archivo o método, fecha, ambiente, resultado observado, enlace de evidencia y defecto asociado si aplica. 

## Fuentes

- [Tablero Trello](https://trello.com/b/x6cLRnnY/cesfam-san-pedro) — exportación `x6cLRnnY - cesfam-san-pedro.json`.
- [Repositorio SIGRI](https://github.com/carlosMoya25/CESFAM-SAN-PEDRO) — archivo `Historial_Commits_SIGRI.txt`.
- [Registro de evidencias y limitaciones](08_Registro_Evidencias_Reconstruidas.md).
