# Consolidación de evidencias de la metodología Scrum

**Proyecto:** SIGRI — Sistema Integral de Gestión de Recursos Institucionales  
**Cliente:** CESFAM San Pedro  
**Asignatura:** Capstone  
**Etapa:** Fase 3  
**Versión:** 1.0  
**Fecha de elaboración:** 05/12/2026

## 1. Introducción

Durante el desarrollo del proyecto SIGRI, el equipo utilizó la metodología Scrum para organizar, planificar y gestionar las actividades relacionadas con la construcción del sistema.

Como parte del proceso de mejora continua y considerando la retroalimentación recibida durante la Fase 2, se realizó una consolidación de la documentación metodológica, utilizando los registros disponibles en Trello, GitHub y los documentos elaborados durante el desarrollo del proyecto.

Esta actividad tiene como finalidad fortalecer la organización, trazabilidad y presentación de las evidencias del trabajo realizado.

## 2. Objetivo

Consolidar los antecedentes asociados a la metodología Scrum, facilitando la identificación de las actividades desarrolladas, las responsabilidades de los integrantes, los objetivos de cada sprint y los incrementos del producto.

## 3. Fuentes de información

| Fuente | Información utilizada |
|---     |---                    |
| Trello | Historias de usuario, planificación, asignación de actividades y seguimiento de tareas. |
| GitHub | Historial de versiones, modificaciones del código y contribuciones de los integrantes. |
| Planes de pruebas QA | Casos de prueba, criterios de aceptación y resultados registrados. |
| Documentación del proyecto | Requisitos, alcance, objetivos y antecedentes técnicos. |

## 4. Documentación consolidada

| Documento | Propósito |
|---|---|
| Product Vision | Definir la visión, alcance y propuesta de valor del sistema. |
| Product Backlog | Organizar las historias de usuario y requisitos del producto. |
| Definition of Done | Establecer los criterios de finalización y calidad. |
| Sprint 1 | Documentar el desarrollo de la estructura inicial, autenticación y gestión de usuarios. |
| Sprint 2 | Documentar el desarrollo del módulo de requerimientos TI. |
| Sprint 3 | Documentar el desarrollo de los módulos de inventario y farmacia. |
| Matriz de trazabilidad | Relacionar los requisitos con las actividades de desarrollo y las pruebas del sistema. |

## 5. Mejoras incorporadas durante la Fase 3

- Centralización de la documentación metodológica.
- Consolidación de las historias de usuario.
- Organización de las actividades correspondientes a cada sprint.
- Identificación de los objetivos e incrementos del producto.
- Relación entre las actividades registradas en Trello y las contribuciones de GitHub.
- Documentación de los criterios de calidad y finalización.
- Fortalecimiento de la trazabilidad de los requisitos y las pruebas.
- Identificación de antecedentes pendientes de validación.

## 6. Consideraciones sobre las evidencias

La documentación consolidada durante la Fase 3 se elaboró a partir de los antecedentes disponibles del proyecto.

Los registros originales se mantienen como fuentes de respaldo. Aquellos antecedentes que no cuentan con evidencia suficiente se identifican como pendientes de validación, evitando atribuir fechas, reuniones o resultados que no puedan ser acreditados.

## 7. Integrantes del proyecto

- Carlos Moya Riquelme.
- José Tomás Frías.
- Ivannia Carrasco Naranjo.

## 8. Conclusión

La consolidación de las evidencias metodológicas permite mejorar la organización del proyecto SIGRI, fortalecer la trazabilidad del proceso de desarrollo y facilitar la evaluación de las actividades realizadas por el equipo.

Asimismo, representa una acción de mejora continua frente a la retroalimentación recibida durante la Fase 2, contribuyendo a una presentación más clara, ordenada y verificable del proyecto durante la Fase 3.

## 9. Fuentes de respaldo

- [Tablero Trello — CESFAM San Pedro](https://trello.com/b/x6cLRnnY/cesfam-san-pedro).
- [Repositorio GitHub — SIGRI](https://github.com/carlosMoya25/CESFAM-SAN-PEDRO).
- Historial de commits del proyecto.
- Planes de pruebas QA.
- Documentación técnica y académica del proyecto.

## 10. Verificación técnica de trazabilidad — 13/12/2026

La versión 2.0 de la [matriz de trazabilidad](07_Matriz_Trazabilidad.md) sustituye las asociaciones candidatas por referencias a diffs consultados y métodos de prueba ejecutados. Se incorporaron 11 casos para login, requerimientos, alta de artículos y PDF. La revisión abarca 18 historias o tarjetas, incluida RBAC.

La ejecución sobre el código base `45f734e`, más las pruebas locales identificadas por SHA-256, registró **331 pruebas: 330 aprobadas y 1 con error**, sin omisiones. Se utilizó SQLite en memoria con `ATOMIC_REQUESTS=True`, sin cargar `.env` ni acceder a la base del VPS. Esto no equivale a una validación de concurrencia MySQL, de Google OAuth real ni a la aceptación del cliente.

El error del dashboard de inventario y las brechas de alcance se identifican en la matriz como DT-01 a DT-05. La entrega de medicamentos no se presenta como un registro clínico de pacientes. El bloqueo vigente de 3 intentos por 15 minutos se distingue del criterio histórico de 2 intentos por 1 minuto.

Evidencia reproducible: [resultados individuales](../QA/Ejecucion_2026-12-13/Resultados_por_prueba.txt), [entorno y resultados estructurados](../QA/Ejecucion_2026-12-13/Resultados.json), [casos por historia](../QA/Ejecucion_2026-12-13/Casos_trazados.md) y [diffs consultados](../QA/Ejecucion_2026-12-13/Commits_inspeccionados.md). Se conserva íntegra la evidencia del 05/12/2026; los resultados nuevos no se atribuyen retrospectivamente a los sprints ni a sus commits.

## 11. Corrección de los errores QA y repetición MySQL — 13/12/2026

La [nueva evidencia QA](../QA/Ejecucion_2026-12-13_Correccion/Resumen_QA.txt) registra la reproducción de los 11 errores anteriores y una ejecución final de **332 pruebas aprobadas de 332, sin fallos, errores ni omisiones**, en MySQL temporal aislado. La cobertura de sentencias medida nuevamente fue **89,54 %**.

Se corrigió la reentrada del bloqueo del programador de respaldos, se evitó el cierre duplicado de una respuesta de descarga en la prueba y se actualizó la consulta del contexto del dashboard en la prueba de inventario. Los nueve errores posteriores de respaldos eran una propagación de la conexión transaccional cerrada. Se añadió una prueba entre conexiones MySQL reales para comprobar exclusión y liberación del bloqueo.

El registro inicial de 331 casos sobre SQLite y su error se conserva como antecedente; no representa el resultado final de esta corrección. La evidencia del 05/12/2026 tampoco se modifica. La [resolución por método](../QA/Ejecucion_2026-12-13_Correccion/Resolucion_errores.md) y los hashes permiten contrastar las fuentes ejecutadas. DT-01 queda cerrado en la matriz. No se modificó el VPS ni se ensayó un ciclo de restauración real en producción.
