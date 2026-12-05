# Product Vision

**SIGRI — CESFAM San Pedro | Capstone | Fase 3**  
**Versión:** 1.0 propuesta · **Fecha de consolidación:** 05/12/2026  
**Estado:** reconstrucción documental pendiente de validación del equipo.

## Problema y destinatarios

La gestión de soporte TI, inventario y farmacia requiere información organizada y trazable, con control de existencias por ubicación. SIGRI busca centralizar estos procesos para el CESFAM San Pedro y sus anexos, reduciendo el riesgo de pérdida de información y facilitando el seguimiento. Esta formulación es una síntesis retrospectiva, no un acta de aprobación del cliente.

## Visión del producto

Para los funcionarios, técnicos y encargados del CESFAM, SIGRI es una plataforma web de gestión integrada que permite registrar solicitudes, administrar recursos y medicamentos y consultar su historial mediante acceso según roles.

## Objetivos y alcance

| Área | Resultado buscado |
|---|---|
| Requerimientos TI | Registrar, asignar, seguir y cerrar solicitudes. |
| Inventario | Catálogo, entradas, salidas y consulta por anexo. |
| Farmacia | Medicamentos, movimientos, entregas a pacientes y existencias independientes. |
| Transversal | Autenticación, autorización, reportes y trazabilidad. |

No se establece como alcance una ficha clínica integral ni prescripción médica. La ampliación del alcance requiere validación del cliente.

## Usuarios y valor

| Usuario | Valor esperado |
|---|---|
| Funcionario | Seguimiento de solicitudes propias. |
| Técnico TI | Gestión centralizada de atención. |
| Encargado de inventario | Control de recursos y movimientos. |
| Encargado de farmacia | Control de medicamentos y entregas. |
| Administrador | Supervisión y control de acceso. |

## Indicadores propuestos (sin medición disponible)

- Proporción de solicitudes con historial completo.
- Concordancia entre existencias físicas y registradas por anexo.
- Proporción de movimientos con responsable, fecha y ubicación.
- Cumplimiento de criterios de aceptación y permisos.

## Organización y enfoque

El tablero identifica a Carlos como Product Owner y a los tres integrantes como Developers; la tarjeta Scrum Master no tiene miembro asignado. La asignación formal debe confirmarse. Se utiliza Trello para tareas y GitHub para cambios de código. El desarrollo se organiza en tres incrementos: base y acceso, requerimientos TI, inventario y farmacia. La solución utiliza Django y MySQL según los antecedentes del proyecto; el entorno desplegado debe contrastarse con el manual técnico.

## Validación pendiente

Confirmar visión, alcance, indicadores y responsables con el equipo y el representante del CESFAM. No se acredita aprobación formal ni beneficios cuantificados.

## Fuentes

- [Tablero Trello](https://trello.com/b/x6cLRnnY/cesfam-san-pedro) — exportación `x6cLRnnY - cesfam-san-pedro.json`.
- [Repositorio SIGRI](https://github.com/carlosMoya25/CESFAM-SAN-PEDRO) — archivo `Historial_Commits_SIGRI.txt`.
- [Registro de evidencias y limitaciones](08_Registro_Evidencias_Reconstruidas.md).
