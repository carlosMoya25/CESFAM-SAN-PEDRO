# Sprint 3

**SIGRI — CESFAM San Pedro | Capstone | Fase 3**  
**Versión:** 1.0 propuesta · **Fecha de consolidación:** 05/12/2026  
**Estado:** reconstrucción documental pendiente de validación del equipo.

## Registro de planificación

Fuente: [Sprint 3 Gestión de Farmacia e integración con Inventario](https://trello.com/c/rPYo578d).

Fechas planificadas: **15/10/2026–28/10/2026**, dos semanas. Estado textual: Finalizado. 
## Descripción y planificación registrada



**Duración:** 2 semanas
**Fecha de inicio:** 15 de octubre de 2026
**Fecha de término:** 28 de octubre de 2026
**Estado:** Finalizado

## 1. Sprint Goal – Objetivo del Sprint

Desarrollar e integrar las funcionalidades principales de los módulos de Inventario y Farmacia del sistema SIGRI, permitiendo registrar artículos y medicamentos, gestionar movimientos de stock, controlar las existencias por ubicación y mantener la trazabilidad de las operaciones realizadas en el CESFAM San Pedro y sus anexos.

Al finalizar el Sprint se espera contar con funcionalidades operativas que permitan administrar los recursos de ambas áreas, manteniendo un registro organizado y actualizado de las existencias.

## 2. Historias de usuario consideradas

**HU-08 – Registrar artículos**

Permitir al encargado de inventario registrar y administrar artículos informáticos e insumos, incorporando sus datos al catálogo general del sistema.

**HU-09 – Movimiento de inventario**

Implementar el registro de entradas y salidas de artículos, actualizando las existencias correspondientes y manteniendo un historial de las operaciones.

**HU-10 – Consultar stock por anexo**

Permitir consultar las existencias disponibles de cada artículo según el establecimiento, anexo o ubicación correspondiente.

**HU-11 – Gestión de medicamentos**

Permitir al encargado de farmacia registrar, editar y consultar medicamentos, manteniendo actualizado el catálogo farmacéutico.

**HU-12 – Registro de entradas de farmacia**

Implementar el registro de entradas de medicamentos, actualizando las existencias de la farmacia o ubicación correspondiente.

**Funcionalidades adicionales planificadas**

- Dashboard de farmacia con indicadores generales.
- Registro de salidas de medicamentos.
- Historial independiente de movimientos de farmacia.
- Control de existencias por ubicación.
- Integración de información entre los módulos de Inventario y Farmacia.

Estas funcionalidades deberán quedar vinculadas a historias de usuario o elementos específicos del Sprint Backlog, con sus respectivos criterios de aceptación.

## 3. Actividades principales

### Gestión de Inventario

- Completar el registro y administración de artículos.
- Implementar o finalizar los movimientos de entrada y salida.
- Validar las cantidades disponibles antes de realizar salidas.
- Mantener el stock independiente de cada anexo.
- Permitir consultar las existencias por ubicación.
- Verificar el almacenamiento y la trazabilidad de los movimientos.

### Gestión de Farmacia

- Implementar el dashboard con información general de farmacia.
- Desarrollar el registro y administración de medicamentos.
- Implementar el registro de entradas y salidas de medicamentos.
- Actualizar automáticamente las existencias correspondientes.
- Implementar el historial independiente de movimientos.
- Validar la información y las reglas de negocio del módulo.

### Integración y pruebas

- Verificar la relación entre medicamentos y artículos de inventario.
- Comprobar la independencia del stock por ubicación.
- Validar los permisos de acceso según los roles.
- Ejecutar pruebas funcionales.
- Corregir los errores identificados.
- Registrar las evidencias de desarrollo y pruebas.

## 4. Reglas de negocio principales

- Cada artículo o medicamento debe estar correctamente identificado.
- Las cantidades registradas en los movimientos deben ser válidas y mayores que cero.
- No se deben permitir salidas superiores a las existencias disponibles.
- Cada ubicación debe mantener su propio stock.
- La farmacia central y el CESFAM San Pedro deben administrar existencias independientes, aunque la farmacia se encuentre físicamente dentro del establecimiento.
- Los movimientos deben registrar información suficiente para identificar el artículo, cantidad, fecha, ubicación y responsable.
- Las operaciones deben mantener la integridad de la información almacenada.
- El acceso a las funcionalidades debe respetar los permisos definidos para cada rol.

## 5. Seguimiento del Sprint

Durante el desarrollo se utilizará Trello para visualizar el estado de las historias y tareas, y GitHub para mantener evidencia del código implementado.

En cada Daily Scrum, el equipo deberá:

- Revisar el progreso hacia el Sprint Goal.
- Identificar dificultades y dependencias entre funcionalidades.
- Evaluar si es necesario adaptar el Sprint Backlog.
- Coordinar las actividades para el siguiente día de trabajo.
- Actualizar el estado de las tareas según el avance real.

Cada tarjeta deberá mantener la relación entre la actividad planificada, los cambios realizados en GitHub y el resultado funcional obtenido.

## 6. Definition of Done (DoD)

Una historia de usuario se considerará terminada cuando:

- La funcionalidad esté implementada y operativa.
- Cumpla los criterios de aceptación definidos.
- Las reglas de negocio correspondientes estén verificadas.
- Se hayan ejecutado las pruebas funcionales necesarias.
- No existan errores críticos conocidos.
- El código se encuentre integrado en la rama acordada por el equipo.
- Existan commits verificables asociados al desarrollo.
- La tarjeta de Trello tenga actualizado su estado y evidencias.
- La funcionalidad pueda demostrarse durante la Sprint Review.

Las historias que no cumplan estos criterios permanecerán pendientes y deberán ser evaluadas para su planificación posterior.

## 7. Incremento esperado

Al finalizar el Sprint 3 se espera disponer de una versión funcional e integrada de los módulos de Inventario y Farmacia que permita:

- Registrar artículos y medicamentos.
- Gestionar movimientos de entrada y salida.
- Consultar existencias por ubicación.
- Mantener el stock independiente por anexo.
- Consultar el historial de operaciones.
- Visualizar información general de farmacia.
- Aplicar controles de permisos y validaciones.

El incremento deberá poder demostrarse mediante la ejecución de funcionalidades reales y evidencias de pruebas.

##

## Sprint Backlog consolidado

| ID | Actividad | Miembros de tarjeta | Estado de verificación |
|---|---|---|---|
| HU-08 | [HU-08 Registrar articulos](https://trello.com/c/KDq3XS9P) | Carlos Patricio Moya Riquelme | Pendiente de validar DoD |
| HU-09 | [HU-09 Movimiento de inventario](https://trello.com/c/83OAkmIX) | Carlos Patricio Moya Riquelme | Pendiente de validar DoD |
| HU-10 | [HU-10 consultar Stock](https://trello.com/c/cMDOSdjy) | Ivannia Carrasco Naranjo | Pendiente de validar DoD |
| HU-11 | [HU-11 Gestión de medicamentos](https://trello.com/c/Mqh9xcl7) | JOSE TOMÁS BARTOLOMÉ FRÍAS CARAMORI, Carlos Patricio Moya Riquelme | Pendiente de validar DoD |
| HU-12 | [HU-12 Registro de entradas](https://trello.com/c/scWoghNd) | Sin miembro asignado en tarjeta | Pendiente de validar DoD |
| HU-13 | [HU-13 Salidas y entregas de medicamentos](https://trello.com/c/qiHCpeZ2) | Carlos Patricio Moya Riquelme, JOSE TOMÁS BARTOLOMÉ FRÍAS CARAMORI | Pendiente de validar DoD |
| HU-14 | [HU-14 Historial independiente de Farmacia](https://trello.com/c/yZ1hTW4d) | Carlos Patricio Moya Riquelme, JOSE TOMÁS BARTOLOMÉ FRÍAS CARAMORI | Pendiente de validar DoD |
| HU-15 | [HU-15 Stock independiente por anexo](https://trello.com/c/jLSybxmL) | Carlos Patricio Moya Riquelme | Pendiente de validar DoD |

## Evidencia Git relacionada

- [`035cd8f`](https://github.com/carlosMoya25/CESFAM-SAN-PEDRO/commit/035cd8fb62e0c96a04ca35bc4778dd8d81988f4c) — 2026-10-22, Carlos Moya Riquelme: Gestion de inventario, registro de articulos, movimientos, consultas (fecha de commit: 2026-10-22).
- [`027447b`](https://github.com/carlosMoya25/CESFAM-SAN-PEDRO/commit/027447b8a4f81f1f50c489deeb5f3038fcf28cf3) — 2026-10-29, Carlos Moya Riquelme: Farmacia: registrar entrada, traslados y medicamentos (fecha de commit: 2026-10-29).
- [`cb974eb`](https://github.com/carlosMoya25/CESFAM-SAN-PEDRO/commit/cb974eb48a2ec6a633efadb7b8ba88f172302077) — 2026-11-04, JoFrias: Farmacia: registrar entregas a pacientes (fecha de commit: 2026-11-04).
- [`e2d6bf8`](https://github.com/carlosMoya25/CESFAM-SAN-PEDRO/commit/e2d6bf824ba085b915ef138bd71131f072633521) — 2026-11-12, JoFrias: Farmacia: filtrar historial por responsable (fecha de commit: 2026-11-12).
- [`143d0c5`](https://github.com/carlosMoya25/CESFAM-SAN-PEDRO/commit/143d0c5d39f44c9d68f02bea9719b5398a44c1f0) — 2026-11-13, Carlos Moya Riquelme: Actualización SIGRI Fase 2 - Reportes y documentación (fecha de commit: 2026-11-13).
- [`b9d08de`](https://github.com/carlosMoya25/CESFAM-SAN-PEDRO/commit/b9d08de8a40a1523deafe081f06d8f0b304ec868) — 2026-11-12, Ivanniacn: Implementación de reportes SIGRI y mejoras de módulos (fecha de commit: 2026-11-12).

Los commits son candidatos de trazabilidad; no certifican por sí solos autoría exclusiva, aceptación ni integración en main.

Los cambios del 29/10 y noviembre son posteriores al término planificado. Se registran como evidencia posterior relacionada, no como cumplimiento dentro del plazo. HU-16 y HU-17 se mantienen como ampliaciones posteriores por confirmar.

## Sprint Review — reconstrucción pendiente

El incremento esperado está descrito arriba. No se acredita fecha, asistentes, demostración efectiva ni aceptación del cliente. Registrar esos datos únicamente si existe evidencia original; en caso contrario realizar una revisión actual fechada.

## Retrospectiva — propuesta para sesión actual

Revisar qué funcionó, qué obstáculos existieron, qué evidencias faltaron y acordar una acción de mejora con responsable y plazo. No se presenta como reunión histórica realizada.

## Cierre y DoD

Contrastar cada historia con [DoD](03_Definition_of_Done.md) y [matriz](07_Matriz_Trazabilidad.md). Resultado de cierre: pendiente de validación documental.


## Fuentes

- [Tablero Trello](https://trello.com/b/x6cLRnnY/cesfam-san-pedro) — exportación `x6cLRnnY - cesfam-san-pedro.json`.
- [Repositorio SIGRI](https://github.com/carlosMoya25/CESFAM-SAN-PEDRO) — archivo `Historial_Commits_SIGRI.txt`.
- [Registro de evidencias y limitaciones](08_Registro_Evidencias_Reconstruidas.md).
