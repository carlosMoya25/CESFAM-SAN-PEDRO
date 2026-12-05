# Product Backlog

**SIGRI — CESFAM San Pedro | Capstone | Fase 3**  
**Versión:** 1.0 propuesta · **Fecha de consolidación:** 05/12/2026  
**Estado:** reconstrucción documental pendiente de validación del equipo.

## Inventario de historias

Todas las tarjetas siguientes aparecen en la lista **Terminado** de la exportación. Esto no acredita por sí solo el cumplimiento del DoD. Los identificadores con asterisco son normalizaciones propuestas; RBAC conserva una tarjeta separada sin número HU.

| ID | Historia | Sprint | Prioridad textual | Miembros de tarjeta | Fuente |
|--- |---       |---     |---|---|---|
| HU-01| Login | 1 | Alta | Carlos Patricio Moya Riquelme, JOSE TOMÁS BARTOLOMÉ FRÍAS CARAMORI | [HU-01 Implementar Login](https://trello.com/c/fK3EdybJ) |
| RBAC | Roles y permisos | 1 | Alta | Carlos Patricio Moya Riquelme, JOSE TOMÁS BARTOLOMÉ FRÍAS CARAMORI | [roles y permisos](https://trello.com/c/sUTpmKzV) |
| HU-02 | Consulta de requerimientos propios | 2 | Alta | Carlos Patricio Moya Riquelme, JOSE TOMÁS BARTOLOMÉ FRÍAS CARAMORI | [HU-02 Modulo de requerimientos](https://trello.com/c/w2AERrAP) |
| HU-03 | Crear requerimiento | 2 | Alta | Carlos Patricio Moya Riquelme, JOSE TOMÁS BARTOLOMÉ FRÍAS CARAMORI | [HU-03 Crear un requerimiento](https://trello.com/c/dyKgnPFh) |
| HU-04 | Historial de requerimientos | 2 | Alta | Sin miembro asignado en tarjeta | [HU-04 Historial de requerimientos](https://trello.com/c/cgIgfssP) |
| HU-05 | Panel técnico | 2 | Alta | Sin miembro asignado en tarjeta | [HU-05- panel tecnico](https://trello.com/c/ojiY5Zoc) |
| HU-06 | Autoasignación | 2 | Alta | Sin miembro asignado en tarjeta | [HU-06 Autoasignar requerimiento](https://trello.com/c/K7XEdKs5) |
| HU-07 | Cambio de estado | 2 | Alta | Sin miembro asignado en tarjeta | [HU-07 Cambiar estado de requerimiento](https://trello.com/c/XyPJm0Al) |
| HU-08 | Registrar artículos | 3 (plan) | Alta | Carlos Patricio Moya Riquelme | [HU-08 Registrar articulos](https://trello.com/c/KDq3XS9P) |
| HU-09 | Movimientos de inventario | 3 (plan) | Alta | Carlos Patricio Moya Riquelme | [HU-09 Movimiento de inventario](https://trello.com/c/83OAkmIX) |
| HU-10 | Stock por anexo | 3 (plan) | Alta | Ivannia Carrasco Naranjo | [HU-10 consultar Stock](https://trello.com/c/cMDOSdjy) |
| HU-11 | Gestión de medicamentos | 3 (plan) | No indicada | JOSE TOMÁS BARTOLOMÉ FRÍAS CARAMORI, Carlos Patricio Moya Riquelme | [HU-11 Gestión de medicamentos](https://trello.com/c/Mqh9xcl7) |
| HU-12 | Entradas de farmacia | 3 (plan) | No indicada | Sin miembro asignado en tarjeta | [HU-12 Registro de entradas](https://trello.com/c/scWoghNd) |
| HU-13 | Salidas y entregas | 3 (plan) | Alta | Carlos Patricio Moya Riquelme, JOSE TOMÁS BARTOLOMÉ FRÍAS CARAMORI | [HU-13 Salidas y entregas de medicamentos](https://trello.com/c/qiHCpeZ2) |
| HU-14 | Historial de farmacia | 3 (plan) | Alta | Carlos Patricio Moya Riquelme, JOSE TOMÁS BARTOLOMÉ FRÍAS CARAMORI | [HU-14 Historial independiente de Farmacia](https://trello.com/c/yZ1hTW4d) |
| HU-15 | Stock independiente | 3 (plan) | Alta | Carlos Patricio Moya Riquelme | [HU-15 Stock independiente por anexo](https://trello.com/c/jLSybxmL) |
| HU-16* | Pacientes y entregas | Posterior / confirmar | Alta | Sin miembro asignado en tarjeta | [registrar pacientes y entrega de medicamentos](https://trello.com/c/7TQ4DS8r) |
| HU-17* | Reportes PDF | Posterior / confirmar | Media | Carlos Patricio Moya Riquelme | [Reportes PDF](https://trello.com/c/mf65rdf9) |

## Detalle funcional y criterios originales

Se conserva el contenido de las tarjetas para evitar sustituir sus criterios por supuestos. Las declaraciones de estado y DoD dentro de cada tarjeta son texto de origen, no resultados certificados.

### HU-01 — Login

Fuente: [HU-01 Implementar Login](https://trello.com/c/fK3EdybJ).

**Módulo:** Autenticación y Seguridad
**Rol:** Funcionario y usuarios autorizados
**Prioridad:** Alta
**Sprint:** 1

### Historia de usuario

Como funcionario del CESFAM San Pedro, quiero iniciar sesión utilizando mi correo electrónico institucional y contraseña, para acceder de manera segura al sistema y utilizar las funcionalidades correspondientes a mi rol.

### Objetivo funcional

Implementar un sistema de autenticación que permita validar las credenciales de los usuarios registrados, controlar el acceso según sus roles y proteger la información del sistema frente a intentos de acceso no autorizados.

### Criterios de aceptación

- **CA-01:** El sistema debe permitir iniciar sesión mediante correo electrónico y contraseña.
- **CA-02:** El sistema debe verificar que las credenciales correspondan a un usuario registrado y habilitado.
- **CA-03:** Si las credenciales son incorrectas, debe mostrar un mensaje de error sin revelar cuál de los datos es inválido.
- **CA-04:** Después de 2 intentos fallidos consecutivos, la cuenta debe bloquearse temporalmente durante 1 minuto.
- **CA-05:** El sistema debe mostrar un mensaje informativo cuando se produzca un bloqueo temporal.
- **CA-06:** Después de iniciar sesión correctamente, el usuario debe ser redirigido al dashboard correspondiente.
- **CA-07:** El sistema debe controlar el acceso a las funcionalidades según el rol asignado.
- **CA-08:** El usuario debe poder cerrar sesión de manera segura.
- **CA-09:** El sistema debe cerrar automáticamente la sesión después del período de inactividad configurado.
- **CA-10:** Los usuarios no autenticados no deben poder acceder a las páginas protegidas.

###

### RBAC — Roles y permisos

Fuente: [roles y permisos](https://trello.com/c/sUTpmKzV).

**Módulo:** Gestión de Usuarios y Seguridad
**Rol:** Administrador
**Prioridad:** Alta
**Sprint:** 1

### Historia de usuario

Como administrador del sistema, quiero asignar roles y permisos a los funcionarios del CESFAM San Pedro, para controlar el acceso a los diferentes módulos y garantizar que cada usuario pueda realizar únicamente las acciones autorizadas según sus funciones.

### Objetivo funcional

Implementar un sistema de control de acceso basado en roles (RBAC), que permita establecer diferentes niveles de autorización para los usuarios, restringiendo el acceso a módulos, funcionalidades e información según el rol asignado.

### Roles del sistema

1. **Administrador**

- Acceso a todos los módulos del sistema.
- Crear, editar y administrar usuarios.
- Asignar roles y permisos.
- Supervisar requerimientos e inventarios.
- Consultar información y reportes generales.

1. **Técnico TI**

- Visualizar los requerimientos informáticos.
- Autoasignarse requerimientos sin técnico responsable.
- Cambiar el estado de los requerimientos asignados.
- Registrar acciones y seguimiento técnico.
- Asociar equipos informáticos cuando corresponda.
- Cerrar requerimientos resueltos.
- Consultar el historial de requerimientos.

1. **Funcionario**

- Iniciar sesión en el sistema.
- Registrar nuevos requerimientos informáticos.
- Visualizar sus propios requerimientos.
- Consultar el estado y seguimiento de sus solicitudes.
- Acceder únicamente a las funcionalidades autorizadas.

1. **Encargado de Farmacia**

- Acceder al módulo de farmacia.
- Consultar medicamentos disponibles.
- Registrar entregas de medicamentos.
- Asociar entregas a pacientes.
- Actualizar existencias mediante movimientos de entrega.
- Consultar el historial de movimientos de farmacia.

1. **Encargado de Inventario**

- Acceder al módulo de inventario.
- Registrar y administrar artículos.
- Registrar entradas y salidas de productos.
- Realizar transferencias entre dependencias autorizadas.
- Consultar stock disponible.
- Revisar movimientos e historial de inventario.

### Criterios de aceptación

- **CA-01:** Cada usuario debe tener un rol asignado en el sistema.
- **CA-02:** El sistema debe identificar el rol del usuario después de iniciar sesión.
- **CA-03:** Cada usuario debe visualizar únicamente los módulos y opciones correspondientes a sus permisos.
- **CA-04:** El Administrador debe poder asignar y modificar roles.
- **CA-05:** El Técnico TI debe acceder a la gestión de requerimientos según los permisos definidos.
- **CA-06:** El Funcionario debe acceder únicamente a sus propios requerimientos.
- **CA-07:** El Encargado de Farmacia debe acceder a las funcionalidades autorizadas del módulo de farmacia.
- **CA-08:** El Encargado de Inventario debe acceder a las funcionalidades autorizadas del módulo de inventario.
- **CA-09:** Si un usuario intenta acceder a una funcionalidad sin autorización, el sistema debe denegar el acceso.
- **CA-10:** Los permisos deben verificarse desde el servidor, incluso cuando el usuario intente acceder directamente mediante una URL.

### Reglas de negocio

- Los usuarios deben autenticarse antes de acceder a los módulos protegidos.
- Cada usuario tendrá un rol principal asignado.
- Los permisos estarán asociados al rol correspondiente.
- Solo el Administrador podrá modificar los roles de otros usuarios.
- El sistema no debe permitir que un usuario aumente sus propios privilegios.
- Los cambios de rol deben aplicarse de manera segura.
- Los intentos de acceso no autorizado deben ser rechazados.

### Checklist de tareas técnicas

- Crear y configurar los roles del sistema.
- Asociar los usuarios con sus roles.
- Definir permisos para cada rol.
- Implementar restricciones de acceso en las vistas Django.
- Configurar menú dinámico según permisos.
- Implementar validaciones de autorización en el servidor.
- Crear interfaz de administración de roles.
- Verificar restricciones mediante acceso directo a URLs.
- Realizar pruebas de acceso con diferentes usuarios.
- Registrar evidencias de pruebas QA.
- Integrar cambios al repositorio GitHub.

### Casos de prueba QA

- **CP-01:** Verificar acceso del Administrador a todos los módulos.
- **CP-02:** Verificar acceso del Técnico TI a los requerimientos.
- **CP-03:** Comprobar que el Funcionario solo visualice sus requerimientos.
- **CP-04:** Verificar acceso del Encargado de Farmacia a su módulo.
- **CP-05:** Verificar acceso del Encargado de Inventario a su módulo.
- **CP-06:** Intentar acceder a administración con un usuario sin permisos.
- **CP-07:** Intentar acceder directamente a una URL restringida.
- **CP-08:** Modificar el rol de un usuario y verificar los permisos resultantes.
- **CP-09:** Comprobar que un usuario no pueda modificar su propio rol sin autorización.

### Definition of Done (DoD)

La historia se considera terminada cuando:

- Todos los roles definidos están configurados.
- Los permisos están implementados y validados.
- Los usuarios solo pueden acceder a sus funcionalidades autorizadas.
- Las restricciones funcionan tanto en la interfaz como en el servidor.
- Los criterios de aceptación se cumplen.
- Las pruebas QA se ejecutaron satisfactoriamente.
- Las evidencias están adjuntas en Trello.
- Los cambios están integrados al repositorio GitHub.
- La funcionalidad está preparada para demostrarse en el Sprint Review.

### HU-02 — Consulta de requerimientos propios

Fuente: [HU-02 Modulo de requerimientos](https://trello.com/c/w2AERrAP).

**Módulo:** Gestión de Requerimientos
**Rol:** Funcionario
**Prioridad:** Alta
**Sprint:** 2

### Historia de usuario

Como funcionario del CESFAM San Pedro, quiero visualizar los requerimientos informáticos que he registrado, para conocer su estado actual y realizar seguimiento a las acciones efectuadas por el personal técnico.

### Objetivo funcional

Permitir que los funcionarios consulten sus requerimientos mediante una interfaz que muestre la información principal de cada solicitud, su estado y el historial de seguimiento, garantizando la privacidad de la información.

### Criterios de aceptación

- **CA-01:** El usuario debe estar autenticado.
- **CA-02:** Solo puede visualizar sus propios requerimientos.
- **CA-03:** El sistema debe mostrar identificador, asunto, fecha, prioridad y estado.
- **CA-04:** Debe poder consultar el detalle de cada requerimiento.
- **CA-05:** Debe visualizar el historial de seguimiento autorizado.
- **CA-06:** Si no existen requerimientos, debe mostrarse un mensaje informativo.
- **CA-07:** El sistema debe impedir el acceso a requerimientos de otros funcionarios, incluso mediante manipulación de URL.

### Reglas de negocio

- Cada requerimiento debe estar asociado al usuario que lo creó.
- El funcionario solo tiene permisos de consulta sobre sus propios requerimientos en esta funcionalidad.
- Los cambios de estado deben quedar registrados en el historial.
- La información debe actualizarse según los cambios registrados por el personal autorizado.

### Definition of Done (DoD)

- Funcionalidad desarrollada e integrada.
- Criterios de aceptación cumplidos.
- Pruebas funcionales realizadas.
- Permisos y restricciones de acceso validados.
- Evidencias de pruebas adjuntadas.
- Código incorporado al repositorio del proyecto.

### HU-03 — Crear requerimiento

Fuente: [HU-03 Crear un requerimiento](https://trello.com/c/dyKgnPFh).

**Módulo:** Gestión de Requerimientos
**Rol:** Funcionario
**Prioridad:** Alta
**Sprint:** 2

### Historia de usuario

Como funcionario del CESFAM San Pedro, quiero registrar un requerimiento informático mediante un formulario, para solicitar soporte técnico y permitir que el área TI pueda gestionar, atender y realizar seguimiento a mi solicitud.

### Objetivo funcional

Implementar una funcionalidad que permita a los funcionarios registrar solicitudes de soporte informático, ingresando los antecedentes necesarios para identificar y describir el problema.

Cada requerimiento deberá almacenarse en la base de datos, quedar asociado automáticamente al usuario que lo creó y contar con un estado inicial que permita realizar su seguimiento.

### Criterios de aceptación

- **CA-01:** El funcionario debe iniciar sesión para acceder al formulario de creación de requerimientos.
- **CA-02:** El sistema debe mostrar un formulario con los campos necesarios para registrar la solicitud.
- **CA-03:** El formulario debe permitir ingresar un asunto o título y una descripción del problema.
- **CA-04:** El sistema debe validar los campos obligatorios antes de guardar el requerimiento.
- **CA-05:** Al registrar la solicitud, el sistema debe asociarla automáticamente al usuario autenticado.
- **CA-06:** El sistema debe registrar automáticamente la fecha y hora de creación.
- **CA-07:** El requerimiento debe guardarse correctamente en la base de datos.
- **CA-08:** El requerimiento debe quedar con un estado inicial "Pendiente".
- **CA-09:** Después de guardar, el sistema debe mostrar un mensaje de confirmación.
- **CA-10:** El funcionario debe poder visualizar el requerimiento creado en su listado de solicitudes.
- **CA-11:** Si ocurre un error de validación, el sistema debe informar qué campos deben corregirse, sin registrar una solicitud incompleta.
- **CA-12:** El sistema debe impedir que usuarios no autenticados creen requerimientos.

### Reglas de negocio

- Cada requerimiento debe estar asociado a un funcionario registrado.
- El usuario creador se obtiene automáticamente de la sesión activa.
- La fecha y hora de creación deben generarse automáticamente.
- Todo nuevo requerimiento debe comenzar en estado "Pendiente".
- Los campos obligatorios deben estar completos antes de registrar la solicitud.
- Cada requerimiento debe contar con un identificador único.
- Un requerimiento recién creado puede permanecer sin técnico asignado hasta su posterior gestión.
- El funcionario no debe poder asignarse permisos técnicos mediante el formulario.
- El registro de requerimientos debe realizarse únicamente mediante las funcionalidades autorizadas.

### Checklist de tareas técnicas

- Diseñar el formulario de creación de requerimientos.
- Definir los campos del requerimiento.
- Crear o verificar el modelo de requerimientos en Django.
- Implementar la vista para crear requerimientos.
- Validar los campos obligatorios.
- Asociar automáticamente el usuario autenticado.
- Registrar fecha y hora de creación.
- Establecer el estado inicial "Pendiente".
- Guardar el requerimiento en la base de datos MySQL.
- Implementar mensaje de confirmación.
- Redirigir al listado o detalle del requerimiento.
- Configurar permisos de acceso.
- Realizar pruebas funcionales y de seguridad.
- Adjuntar evidencias de funcionamiento.
- Integrar el código al repositorio GitHub.

### Casos de prueba QA

- **CP-01:** Crear un requerimiento con todos los campos obligatorios completos.
- **CP-02:** Intentar crear un requerimiento sin asunto.
- **CP-03:** Intentar crear un requerimiento sin descripción.
- **CP-04:** Verificar que el requerimiento quede asociado al usuario autenticado.
- **CP-05:** Comprobar el registro automático de fecha y hora.
- **CP-06:** Verificar que el estado inicial sea "Pendiente".
- **CP-07:** Comprobar que el requerimiento se almacene en MySQL.
- **CP-08:** Verificar que aparezca en el listado del funcionario.
- **CP-09:** Intentar acceder al formulario sin iniciar sesión.
- **CP-10:** Intentar manipular el identificador del usuario creador durante el envío del formulario.
- **CP-11:** Verificar que los datos inválidos no generen registros incompletos o duplicados.

### Definition of Done (DoD)

La historia de usuario se considera terminada cuando:

- El formulario está implementado y funcionando.
- Los datos ingresados se validan correctamente.
- Los requerimientos se almacenan en MySQL.
- Cada solicitud queda asociada al usuario autenticado.
- La fecha, hora y estado inicial se registran automáticamente.
- Los permisos de acceso están implementados.
- Se cumplen todos los criterios de aceptación.
- Las pruebas QA se ejecutaron satisfactoriamente.
- Las evidencias están adjuntas en Trello.
- El código está integrado al repositorio GitHub.
- La funcionalidad está lista para demostrarse en el Sprint Review.

### HU-04 — Historial de requerimientos

Fuente: [HU-04 Historial de requerimientos](https://trello.com/c/cgIgfssP).

**Módulo:** Gestión de Requerimientos
**Rol:** Funcionario
**Prioridad:** Alta
**Sprint:** 2

### Historia de usuario

Como funcionario del CESFAM San Pedro, quiero consultar el historial de mis requerimientos informáticos, para conocer los cambios de estado, las acciones realizadas por el personal técnico y el avance de cada solicitud desde su creación hasta su resolución.

### Objetivo funcional

Implementar una funcionalidad que permita a los funcionarios visualizar el historial de seguimiento de sus requerimientos informáticos, mostrando cronológicamente los cambios de estado, las observaciones y las acciones registradas durante su atención.

Esta funcionalidad busca garantizar la transparencia y trazabilidad del proceso de soporte técnico, permitiendo que cada funcionario conozca el avance de sus solicitudes sin necesidad de consultar directamente al personal TI.

### Criterios de aceptación

- **CA-01:** El funcionario debe iniciar sesión para consultar el historial de sus requerimientos.
- **CA-02:** El sistema debe mostrar únicamente los requerimientos asociados al usuario autenticado.
- **CA-03:** El funcionario debe poder seleccionar un requerimiento para consultar su historial.
- **CA-04:** El historial debe mostrar la fecha y hora de cada actualización.
- **CA-05:** El sistema debe mostrar los cambios de estado realizados durante la atención del requerimiento.
- **CA-06:** El historial debe identificar al Técnico TI responsable de cada intervención, cuando corresponda.
- **CA-07:** El funcionario debe poder visualizar las observaciones de seguimiento autorizadas.
- **CA-08:** Los registros deben presentarse cronológicamente, desde el más reciente al más antiguo.
- **CA-09:** Si el requerimiento no tiene actualizaciones, el sistema debe mostrar un mensaje informativo.
- **CA-10:** El funcionario no debe poder modificar ni eliminar los registros del historial.
- **CA-11:** El sistema debe impedir que un funcionario acceda al historial de requerimientos pertenecientes a otros usuarios.
- **CA-12:** El historial debe mantenerse disponible después de que el requerimiento sea resuelto o cerrado.

### Reglas de negocio

- Cada requerimiento debe estar asociado al funcionario que lo creó.
- Solo el funcionario solicitante y los usuarios con permisos autorizados pueden consultar su historial.
- Los cambios de estado deben registrarse automáticamente.
- Cada registro debe conservar la fecha, hora y usuario responsable de la modificación.
- Las observaciones internas o confidenciales del área TI no deben mostrarse al funcionario.
- El historial debe ser de solo lectura para el funcionario.
- Los registros históricos no deben eliminarse al cerrar un requerimiento.
- Los permisos de acceso deben validarse desde el servidor.
- El historial debe conservar la trazabilidad de las acciones realizadas durante el ciclo de vida del requerimiento.

### Checklist de tareas técnicas

- Diseñar la interfaz del historial de requerimientos.
- Crear o verificar el modelo de historial en Django.
- Relacionar los registros históricos con cada requerimiento.
- Implementar vista para consultar el historial.
- Filtrar requerimientos según el usuario autenticado.
- Recuperar los cambios de estado registrados.
- Mostrar fecha y hora de cada modificación.
- Mostrar el usuario responsable de cada intervención.
- Incorporar observaciones de seguimiento autorizadas.
- Ordenar los registros cronológicamente.
- Implementar mensaje cuando no existan actualizaciones.
- Validar permisos de acceso al historial.
- Impedir modificaciones desde el perfil Funcionario.
- Realizar pruebas funcionales y de seguridad.
- Adjuntar evidencias de pruebas QA.
- Integrar cambios al repositorio GitHub.

### Casos de prueba QA

- **CP-01:** Consultar el historial de un requerimiento propio.
- **CP-02:** Verificar que se muestren los cambios de estado registrados.
- **CP-03:** Comprobar que cada registro muestre fecha y hora.
- **CP-04:** Verificar la identificación del Técnico TI responsable.
- **CP-05:** Comprobar que las observaciones autorizadas sean visibles.
- **CP-06:** Verificar que los registros estén ordenados cronológicamente.
- **CP-07:** Consultar un requerimiento sin actualizaciones.
- **CP-08:** Intentar acceder al historial de otro funcionario modificando la URL.
- **CP-09:** Intentar modificar o eliminar registros históricos con el rol Funcionario.
- **CP-10:** Consultar el historial de un requerimiento cerrado.
- **CP-11:** Intentar acceder al historial sin iniciar sesión.
- **CP-12:** Verificar que las observaciones internas del área TI no sean visibles para usuarios no autorizados.

### Definition of Done (DoD)

La historia de usuario se considera terminada cuando:

- El funcionario puede consultar el historial de sus requerimientos.
- Los registros se muestran correctamente y en orden cronológico.
- Los cambios de estado quedan reflejados en el historial.
- Se visualizan las fechas, responsables y observaciones autorizadas.
- Los permisos de acceso están implementados.
- Los usuarios no pueden acceder a historiales ajenos.
- El historial se mantiene disponible después del cierre.
- Se cumplen todos los criterios de aceptación.
- Las pruebas QA se ejecutaron satisfactoriamente.
- Las evidencias están adjuntas en Trello.
- El código está integrado al repositorio GitHub.
- La funcionalidad está preparada para demostrarse en el Sprint Review.

### HU-05 — Panel técnico

Fuente: [HU-05- panel tecnico](https://trello.com/c/ojiY5Zoc).

**Módulo:** Gestión de Requerimientos
**Rol:** Técnico TI
**Prioridad:** Alta
**Sprint:** 2

### Historia de usuario

Como Técnico TI del CESFAM San Pedro, quiero visualizar en un panel los requerimientos informáticos pendientes de atención, para identificar las solicitudes que necesitan soporte, consultar su información y organizar eficientemente mi trabajo.

### Objetivo funcional

Implementar un panel de gestión que permita al personal Técnico TI consultar los requerimientos informáticos registrados por los funcionarios del CESFAM San Pedro y sus anexos.

El panel deberá presentar información relevante de cada solicitud, permitiendo identificar los requerimientos pendientes, aquellos que se encuentran en proceso y los que ya fueron resueltos.

Esta funcionalidad facilitará la organización del trabajo técnico y permitirá acceder a los detalles de cada requerimiento para su posterior gestión.

### Criterios de aceptación

- **CA-01:** El Técnico TI debe iniciar sesión para acceder al panel técnico.
- **CA-02:** El sistema debe permitir el acceso únicamente a usuarios con rol Técnico TI o permisos equivalentes.
- **CA-03:** El panel debe mostrar los requerimientos registrados en el sistema.
- **CA-04:** El sistema debe permitir identificar claramente los requerimientos pendientes de atención.
- **CA-05:** Cada requerimiento debe mostrar su identificador, asunto, funcionario solicitante, fecha de creación, prioridad y estado.
- **CA-06:** El panel debe identificar si un requerimiento tiene un Técnico TI asignado.
- **CA-07:** El Técnico TI debe poder seleccionar un requerimiento para consultar su información detallada.
- **CA-08:** Los requerimientos pendientes deben visualizarse de manera organizada para facilitar su atención.
- **CA-09:** El sistema debe permitir diferenciar visualmente los estados de los requerimientos.
- **CA-10:** El panel debe mostrar la información actualizada de los requerimientos al consultar o recargar la página.
- **CA-11:** Si no existen requerimientos pendientes, el sistema debe mostrar un mensaje informativo.
- **CA-12:** Los usuarios sin autorización no deben poder acceder al panel técnico, incluso mediante una URL directa.

###

### HU-06 — Autoasignación

Fuente: [HU-06 Autoasignar requerimiento](https://trello.com/c/K7XEdKs5).

**Módulo:** Gestión de Requerimientos
**Rol:** Técnico TI
**Prioridad:** Alta
**Sprint:** 2

### Historia de usuario

Como Técnico TI del CESFAM San Pedro, quiero autoasignarme un requerimiento informático que no tenga un responsable asignado, para asumir su atención, gestionar las acciones necesarias y hacer seguimiento hasta su resolución.

### Objetivo funcional

Implementar una funcionalidad que permita a los Técnicos TI autoasignarse requerimientos pendientes que aún no tengan un responsable.

El sistema deberá verificar que el requerimiento se encuentre disponible para asignación y registrar automáticamente al técnico autenticado como responsable.

Esta funcionalidad permitirá distribuir las solicitudes de soporte informático, evitar asignaciones duplicadas y mantener la trazabilidad de los responsables de cada requerimiento.

### Criterios de aceptación

- **CA-01:** El Técnico TI debe iniciar sesión para acceder a la funcionalidad de autoasignación.
- **CA-02:** El sistema debe permitir visualizar los requerimientos que no tienen un técnico responsable.
- **CA-03:** Los requerimientos disponibles deben mostrar una opción para autoasignarse.
- **CA-04:** Al seleccionar la opción de autoasignación, el sistema debe identificar automáticamente al Técnico TI autenticado.
- **CA-05:** El sistema debe verificar que el requerimiento no tenga un responsable asignado antes de completar la operación.
- **CA-06:** El requerimiento debe quedar asociado al Técnico TI que realizó la autoasignación.
- **CA-07:** El sistema debe guardar la asignación en la base de datos.
- **CA-08:** La asignación debe registrar automáticamente la fecha y hora.
- **CA-09:** El sistema debe registrar la acción en el historial del requerimiento.
- **CA-10:** Después de la autoasignación, el sistema debe mostrar un mensaje de confirmación.
- **CA-11:** El requerimiento asignado debe aparecer identificado con el nombre del técnico responsable.
- **CA-12:** El sistema debe impedir que otro Técnico TI se autoasigne un requerimiento que ya tiene responsable.
- **CA-13:** Los usuarios sin permisos de Técnico TI no deben poder utilizar la funcionalidad.
- **CA-14:** Si dos técnicos intentan autoasignarse simultáneamente el mismo requerimiento, el sistema debe permitir que solo uno complete la operación.

### Reglas de negocio

- Solo los usuarios con rol Técnico TI o permisos equivalentes pueden autoasignarse requerimientos.
- El requerimiento debe encontrarse sin responsable asignado.
- La autoasignación debe realizarse utilizando el usuario autenticado.
- No se debe permitir seleccionar arbitrariamente a otro técnico mediante esta funcionalidad.
- Cada requerimiento debe tener como máximo un técnico responsable principal.
- Un requerimiento ya asignado no puede ser autoasignado nuevamente por otro técnico.
- Los requerimientos cerrados o cancelados no pueden autoasignarse.
- La asignación debe quedar registrada en el historial.
- La autoasignación no debe cambiar automáticamente el estado del requerimiento, salvo que exista una regla de negocio que lo establezca.
- El sistema debe validar nuevamente la disponibilidad del requerimiento al guardar, para evitar asignaciones simultáneas.

### Checklist de tareas técnicas

- Verificar la relación entre requerimientos y Técnicos TI en el modelo Django.
- Identificar los requerimientos sin técnico asignado.
- Incorporar botón "Autoasignarme" en el panel técnico.
- Crear vista Django para procesar la autoasignación.
- Validar que el usuario tenga rol Técnico TI.
- Obtener automáticamente el técnico desde la sesión autenticada.
- Verificar que el requerimiento no tenga responsable.
- Implementar control de concurrencia para evitar asignaciones duplicadas.
- Guardar el técnico responsable en MySQL.
- Registrar fecha y hora de asignación.
- Registrar la acción en el historial del requerimiento.
- Actualizar la información mostrada en el panel técnico.
- Implementar mensaje de confirmación.
- Mostrar mensaje de error cuando el requerimiento ya esté asignado.
- Restringir la autoasignación de requerimientos cerrados o cancelados.
- Ejecutar pruebas funcionales y de seguridad.
- Adjuntar evidencias QA.
- Integrar cambios al repositorio GitHub.

### Casos de prueba QA

- **CP-01:** Autoasignar un requerimiento sin técnico responsable.
- **CP-02:** Verificar que el técnico autenticado quede registrado como responsable.
- **CP-03:** Comprobar que la asignación se guarde correctamente en MySQL.
- **CP-04:** Verificar que se registre la fecha y hora de asignación.
- **CP-05:** Comprobar que la acción aparezca en el historial del requerimiento.
- **CP-06:** Intentar autoasignar un requerimiento que ya tiene responsable.
- **CP-07:** Intentar autoasignar un requerimiento con rol Funcionario.
- **CP-08:** Intentar autoasignar un requerimiento sin iniciar sesión.
- **CP-09:** Intentar autoasignar un requerimiento cerrado.
- **CP-10:** Verificar que el panel técnico muestre al responsable actualizado.
- **CP-11:** Simular que dos Técnicos TI intentan autoasignarse el mismo requerimiento simultáneamente.
- **CP-12:** Verificar que la autoasignación no modifique indebidamente el estado del requerimiento.

### Definition of Done (DoD)

La historia de usuario se considera terminada cuando:

- El Técnico TI puede autoasignarse requerimientos sin responsable.
- La asignación queda almacenada correctamente en MySQL.
- El sistema identifica automáticamente al técnico autenticado.
- Se impiden las asignaciones duplicadas.
- La acción queda registrada en el historial.
- Los permisos de acceso están implementados.
- El panel técnico muestra la asignación actualizada.
- Se cumplen todos los criterios de aceptación.
- Las pruebas QA se ejecutaron satisfactoriamente.
- Las evidencias están adjuntas en Trello.
- El código está integrado al repositorio GitHub.
- La funcionalidad está preparada para demostrarse en el Sprint Review.

### HU-07 — Cambio de estado

Fuente: [HU-07 Cambiar estado de requerimiento](https://trello.com/c/XyPJm0Al).

**Módulo:** Gestión de Requerimientos
**Rol:** Técnico TI
**Prioridad:** Alta
**Sprint:** 2

### Historia de usuario

Como Técnico TI del CESFAM San Pedro, quiero cambiar el estado de los requerimientos informáticos que tengo asignados, para registrar el avance de las solicitudes, mantener actualizado su seguimiento y permitir que los funcionarios conozcan el progreso de la atención hasta su resolución.

### Objetivo funcional

Implementar una funcionalidad que permita al Técnico TI actualizar el estado de los requerimientos informáticos según el avance de su atención.

Cada modificación deberá quedar registrada en el historial del requerimiento, identificando al técnico responsable, el estado anterior, el nuevo estado y la fecha y hora del cambio.

### Estados del requerimiento

- **Pendiente:** Requerimiento registrado que todavía no ha iniciado su atención.
- **En proceso:** Requerimiento que está siendo atendido por un Técnico TI.
- **Resuelto:** El problema informado fue solucionado.
- **Cerrado:** El requerimiento finalizó su proceso de atención y quedó cerrado.
- **Cancelado:** El requerimiento fue anulado por una causa justificada.

### Criterios de aceptación

- **CA-01:** El Técnico TI debe iniciar sesión para acceder a la gestión de requerimientos.
- **CA-02:** El sistema debe permitir visualizar el estado actual del requerimiento.
- **CA-03:** El Técnico TI debe poder cambiar el estado de los requerimientos que tenga asignados.
- **CA-04:** El sistema debe permitir seleccionar únicamente los estados autorizados según el estado actual.
- **CA-05:** Al modificar un estado, el sistema debe guardar el nuevo valor en la base de datos.
- **CA-06:** Cada cambio debe registrar automáticamente la fecha y hora de modificación.
- **CA-07:** El historial debe identificar al usuario que realizó el cambio.
- **CA-08:** El sistema debe registrar el estado anterior y el nuevo estado.
- **CA-09:** El Técnico TI debe poder ingresar una observación sobre el avance o las acciones realizadas.
- **CA-10:** El funcionario solicitante debe poder consultar el estado actualizado de su requerimiento.
- **CA-11:** Los usuarios sin permisos no deben poder modificar el estado de los requerimientos.
- **CA-12:** El sistema debe mostrar un mensaje de confirmación cuando el cambio se registre correctamente.
- **CA-13:** Si ocurre un error, el sistema debe informar el problema y conservar el estado anterior.

###

### HU-08 — Registrar artículos

Fuente: [HU-08 Registrar articulos](https://trello.com/c/KDq3XS9P).

**Módulo:** Gestión de Inventario
**Rol:** Encargado de Inventario
**Prioridad:** Alta
**Sprint:** 3
**Período:** 15-10-2026 al 22-10-2026
**Tiempo estimado:** 1 semana
**Estado:** en revision

## 1. Historia de usuario

Como encargado de inventario del CESFAM San Pedro, quiero registrar nuevos artículos informáticos e insumos en el sistema, para mantener actualizado y organizado el inventario, facilitando el control y la disponibilidad de los recursos del establecimiento y sus anexos.

## 2. Objetivo funcional

Implementar una funcionalidad que permita al encargado de inventario registrar artículos mediante un formulario, incorporando información relevante como nombre, código, categoría, descripción y unidad de medida.

Cada artículo deberá quedar almacenado en la base de datos y disponible para su posterior consulta, administración y registro de movimientos de inventario.

Esta funcionalidad permitirá mantener un catálogo centralizado de artículos, evitar registros duplicados y facilitar el control de los recursos utilizados en las diferentes dependencias del CESFAM.

## 3. Relación con el Sprint Goal

Esta historia contribuye al objetivo del Sprint 3 mediante la implementación del registro de artículos, permitiendo disponer de un catálogo centralizado que servirá como base para gestionar entradas, salidas y transferencias de inventario.

**Nota:** Vincular esta contribución con el Sprint Goal exacto acordado durante el Sprint Planning.

## 4. Requisitos funcionales

- RF-01: El sistema debe permitir registrar nuevos artículos mediante un formulario.
- RF-02: El formulario debe permitir ingresar nombre, código, categoría, descripción y unidad de medida.
- RF-03: El sistema debe validar los campos obligatorios antes de guardar.
- RF-04: El sistema debe evitar la duplicidad de artículos según el código registrado.
- RF-05: Los artículos deben almacenarse en la base de datos MySQL.
- RF-06: Los artículos registrados deben aparecer en el listado general del inventario.
- RF-07: El registro debe estar disponible únicamente para usuarios con los permisos correspondientes.

## 5. Criterios de aceptación

**CA-01 – Registro exitoso**

Dado que el encargado de inventario ha iniciado sesión y cuenta con permisos, cuando completa correctamente el formulario y guarda la información, entonces el sistema debe registrar el artículo y mostrar una confirmación.

**CA-02 – Validación de campos obligatorios**

Dado que el usuario intenta registrar un artículo, cuando deja campos obligatorios sin completar, entonces el sistema debe impedir el registro e indicar los campos que requieren información.

**CA-03 – Prevención de duplicados**

Dado que existe un artículo con un código registrado, cuando el usuario intenta ingresar otro artículo con el mismo código, entonces el sistema debe rechazar el registro e informar que el código ya existe.

**CA-04 – Consulta del artículo**

Dado que se ha registrado correctamente un artículo, cuando el encargado accede al listado general, entonces debe visualizar el nuevo artículo con su información correspondiente.

**CA-05 – Control de permisos**

Dado que un usuario no cuenta con autorización para registrar artículos, cuando intenta acceder a esta funcionalidad, entonces el sistema debe impedir la operación.

**CA-06 – Persistencia de datos**

Dado que un artículo fue registrado correctamente, cuando se consulta nuevamente el catálogo, entonces la información debe permanecer almacenada y disponible.

## 6. Reglas de negocio

- Cada artículo debe contar con un código único.
- Los artículos deben estar asociados a una categoría.
- No se deben permitir registros que incumplan las validaciones definidas.
- El catálogo de artículos debe ser común para el sistema, mientras que las existencias se administran por ubicación o anexo.
- El registro de un artículo no debe generar automáticamente existencias, salvo que exista una regla específica que lo permita.

## 7. Tareas técnicas

- Diseñar o revisar el modelo de artículos en Django.
- Crear o actualizar el formulario de registro.
- Implementar las validaciones de campos obligatorios.
- Implementar la validación de códigos duplicados.
- Desarrollar la vista de creación de artículos.
- Configurar la ruta correspondiente.
- Guardar los artículos en MySQL.
- Integrar el formulario con el listado general.
- Aplicar restricciones de acceso según roles.
- Realizar pruebas funcionales y registrar sus resultados.
- Asociar los commits correspondientes en GitHub.

## 8. Definition of Done (DoD)

La historia se considerará terminada cuando:

- La funcionalidad esté implementada.
- Se cumplan los criterios de aceptación acordados.
- Se hayan realizado las pruebas correspondientes.
- No existan errores críticos conocidos que impidan su funcionamiento.
- El código esté integrado en la rama definida por el equipo.
- Los cambios estén respaldados mediante commits verificables.
- La tarjeta de Trello tenga actualizado su estado y evidencias.
- La funcionalidad pueda demostrarse durante la Sprint Review.

##

### HU-09 — Movimientos de inventario

Fuente: [HU-09 Movimiento de inventario](https://trello.com/c/83OAkmIX).

**Módulo:** Gestión de Inventario
**Rol:** Encargado de Inventario
**Prioridad:** Alta
**Sprint:** Por asignar
**Responsable:** Por asignar
**Estado:** Pendiente de verificar

## 1. Historia de usuario

Como encargado de inventario del CESFAM San Pedro, quiero registrar entradas y salidas de artículos e insumos, para mantener actualizadas las existencias, controlar los recursos disponibles y garantizar la trazabilidad de los movimientos realizados en el establecimiento y sus anexos.

## 2. Objetivo funcional

Implementar una funcionalidad que permita registrar movimientos de entrada y salida de artículos del inventario, actualizando automáticamente las cantidades disponibles en la dependencia correspondiente.

Cada movimiento deberá quedar almacenado en la base de datos, registrando el tipo de operación, artículo, cantidad, fecha, responsable y motivo del movimiento.

Esta funcionalidad permitirá controlar las existencias, evitar salidas superiores al stock disponible y consultar el historial de operaciones realizadas.

## 3. Relación con el Sprint Goal

Esta historia contribuye a implementar el control de movimientos de inventario, permitiendo mantener actualizadas las existencias de artículos informáticos e insumos en cada dependencia del CESFAM San Pedro.

Su implementación depende de contar con artículos previamente registrados mediante la HU-08.

**Sprint Goal:**

## 4. Tipos de movimientos

### Entrada de inventario

Permite incrementar las existencias de un artículo mediante el registro de nuevas unidades recibidas.

Ejemplos:

- Recepción de equipos informáticos.
- Ingreso de materiales de oficina.
- Recepción de insumos médicos.
- Devolución de artículos reutilizables, cuando corresponda.

### Salida de inventario

Permite descontar unidades del stock disponible cuando un artículo es entregado, utilizado o retirado del inventario.

Ejemplos:

- Entrega de insumos para su utilización.
- Utilización de materiales informáticos.
- Retiro de artículos por deterioro o baja autorizada.
- Entrega de equipos o accesorios para uso institucional.

Las transferencias entre dependencias se documentarán de forma independiente si forman parte del alcance acordado.

## 5. Requisitos funcionales

- RF-01: Permitir registrar entradas y salidas de inventario.
- RF-02: Permitir seleccionar artículos previamente registrados.
- RF-03: Identificar la dependencia o anexo del movimiento.
- RF-04: Validar que las cantidades ingresadas sean mayores que cero.
- RF-05: Actualizar automáticamente las existencias correspondientes.
- RF-06: Impedir salidas superiores al stock disponible.
- RF-07: Registrar fecha, hora y usuario responsable.
- RF-08: Permitir registrar el motivo u observación del movimiento.
- RF-09: Almacenar el historial de movimientos en MySQL.
- RF-10: Permitir consultar los movimientos registrados.
- RF-11: Restringir las operaciones según los permisos del usuario.
- RF-12: Garantizar que el registro del movimiento y la actualización del stock se realicen como una única operación consistente.

## 6. Criterios de aceptación

**CA-01 – Autenticación y permisos**

Dado que un usuario desea registrar un movimiento, cuando accede al formulario, entonces el sistema debe verificar que esté autenticado y autorizado para realizar la operación.

**CA-02 – Selección del movimiento**

Dado que el encargado accede al módulo, cuando registra un movimiento, entonces debe poder seleccionar entrada o salida de inventario.

**CA-03 – Selección de artículo**

Dado que existen artículos registrados, cuando el encargado completa el formulario, entonces debe poder seleccionar el artículo correspondiente.

**CA-04 – Validación de cantidades**

Dado que el usuario ingresa una cantidad, cuando esta es igual o inferior a cero, entonces el sistema debe rechazar la operación e informar el error.

**CA-05 – Identificación de dependencia**

Dado que se registra un movimiento, cuando se selecciona una dependencia, entonces el sistema debe asociar la operación al stock de esa ubicación.

**CA-06 – Registro de entrada**

Dado que un artículo tiene 10 unidades disponibles en un anexo, cuando se registra una entrada de 5 unidades, entonces el stock de ese anexo debe actualizarse a 15 unidades.

**CA-07 – Registro de salida**

Dado que un artículo tiene 10 unidades disponibles en un anexo, cuando se registra una salida de 4 unidades, entonces el stock debe actualizarse a 6 unidades.

**CA-08 – Stock insuficiente**

Dado que un artículo tiene 3 unidades disponibles, cuando se intenta registrar una salida de 5 unidades, entonces el sistema debe impedir la operación y mantener el stock en 3 unidades.

**CA-09 – Registro de fecha y responsable**

Dado que un movimiento se registra correctamente, cuando se consulta su información, entonces deben visualizarse la fecha, hora y usuario responsable.

**CA-10 – Motivo del movimiento**

Dado que el encargado registra una operación, cuando completa el formulario, entonces debe poder incorporar el motivo u observación correspondiente.

**CA-11 – Persistencia de información**

Dado que un movimiento se registra exitosamente, cuando se consulta posteriormente, entonces debe encontrarse almacenado en MySQL.

**CA-12 – Confirmación de operación**

Dado que el movimiento se completa correctamente, cuando finaliza el registro, entonces el sistema debe mostrar un mensaje de confirmación.

**CA-13 – Visualización de stock**

Dado que se registra una entrada o salida, cuando se consulta el inventario, entonces debe mostrarse la cantidad actualizada de la dependencia correspondiente.

**CA-14 – Historial de movimientos**

Dado que existen movimientos registrados, cuando el encargado consulta el historial, entonces debe poder visualizar las operaciones realizadas y sus datos correspondientes.

**CA-15 – Restricción de acceso**

Dado que un usuario no posee permisos para registrar movimientos, cuando intenta acceder a esta funcionalidad, entonces el sistema debe impedir la operación.

**CA-16 – Integridad de datos**

Dado que ocurre un error durante el registro, cuando la operación no puede completarse, entonces el sistema no debe guardar movimientos parciales ni modificar incorrectamente las existencias.

**CA-17 – Independencia del stock**

Dado que un artículo tiene existencias en diferentes anexos, cuando se registra una entrada o salida en una ubicación, entonces el stock de las demás dependencias debe mantenerse sin cambios.

**CA-18 – Operaciones simultáneas**

Dado que dos usuarios intentan registrar salidas del mismo artículo y ubicación simultáneamente, cuando las cantidades solicitadas superan el stock disponible en conjunto, entonces el sistema debe impedir que se produzcan existencias negativas.

## 7. Reglas de negocio

- RN-01: Solo los usuarios autorizados podrán registrar movimientos.
- RN-02: Todo movimiento debe estar asociado a un artículo existente.
- RN-03: Las cantidades deben ser números enteros positivos cuando el artículo se administre por unidades indivisibles.
- RN-04: El stock no puede quedar con valores negativos.
- RN-05: Cada dependencia o anexo debe mantener sus existencias independientes.
- RN-06: Una entrada incrementa el stock de la ubicación seleccionada.
- RN-07: Una salida disminuye el stock de la ubicación seleccionada.
- RN-08: Todo movimiento debe contar con un registro histórico verificable.
- RN-09: El sistema debe identificar al usuario responsable y la fecha de cada operación.
- RN-10: El movimiento y la actualización de existencias deben ejecutarse de forma atómica.
- RN-11: Los movimientos registrados deben conservar su trazabilidad; las correcciones deberán realizarse mediante un procedimiento definido por el equipo.
- RN-12: El registro de una operación no debe modificar las existencias de otras ubicaciones.

## 8. Tareas técnicas

**Modelos y base de datos**

- Revisar el modelo de movimientos de inventario.
- Verificar las relaciones con artículos, usuarios y anexos.
- Implementar el almacenamiento del historial.
- Revisar la estructura de stock por ubicación.

**Formularios y vistas**

- Crear o actualizar el formulario de entradas.
- Crear o actualizar el formulario de salidas.
- Implementar las vistas correspondientes.
- Configurar las rutas de acceso.
- Integrar los formularios con el inventario general.

**Validaciones y reglas**

- Validar cantidades positivas.
- Verificar existencias antes de registrar salidas.
- Evitar que el stock resulte negativo.
- Aplicar permisos según roles.
- Implementar operaciones atómicas para mantener la consistencia.
- Controlar operaciones simultáneas sobre el mismo stock.

**Historial y visualización**

- Registrar los datos de cada movimiento.
- Actualizar las existencias de la ubicación.
- Mostrar mensajes de confirmación o error.
- Permitir consultar el historial de operaciones.

**Pruebas y documentación**

- Ejecutar pruebas funcionales.
- Verificar las reglas de negocio.
- Registrar los resultados obtenidos.
- Adjuntar evidencias del funcionamiento.
- Asociar los commits de GitHub a la tarjeta de Trello.

## 9. Definition of Done (DoD)

La historia se considerará terminada cuando:

- Los formularios de entrada y salida funcionen correctamente.
- Se cumplan los criterios de aceptación acordados.
- Las existencias se actualicen en la ubicación correspondiente.
- Se impidan movimientos que generen stock negativo.
- El historial registre correctamente las operaciones.
- Se compruebe el control de acceso por roles.
- Se hayan ejecutado y documentado las pruebas correspondientes.
- No existan errores críticos conocidos.
- El código esté integrado en la rama acordada por el equipo.
- Los commits estén vinculados a la tarjeta de Trello.
- Se adjunten evidencias de las funcionalidades implementadas.
- El incremento pueda demostrarse durante la Sprint Review.

### HU-10 — Stock por anexo

Fuente: [HU-10 consultar Stock](https://trello.com/c/cMDOSdjy).

**Módulo:** Gestión de Inventario
**Rol:** Encargado de Inventario
**Prioridad:** Alta
**Sprint:** Por asignar

### Historia de usuario

Como encargado de inventario del CESFAM San Pedro, quiero consultar el stock disponible de artículos e insumos por dependencia o anexo, para conocer la disponibilidad de recursos, identificar posibles faltantes y facilitar la planificación de su distribución.

### Objetivo funcional

Implementar una funcionalidad que permita visualizar y consultar las existencias de artículos registrados en el sistema de inventario, diferenciando las cantidades disponibles en el CESFAM San Pedro y sus distintos anexos.

El sistema deberá presentar información actualizada del stock, permitiendo realizar búsquedas y filtros por artículo, categoría y dependencia, con el propósito de facilitar el control y la gestión de los recursos institucionales.

### Criterios de aceptación

- **CA-01:** El Encargado de Inventario debe iniciar sesión para acceder a la consulta de stock.
- **CA-02:** El sistema debe mostrar un listado de artículos registrados con sus cantidades disponibles.
- **CA-03:** El usuario debe poder consultar las existencias de una dependencia o anexo específico.
- **CA-04:** El sistema debe permitir buscar artículos por nombre o código.
- **CA-05:** El usuario debe poder filtrar los artículos por categoría.
- **CA-06:** Cada artículo debe mostrar su código, nombre, categoría, dependencia y cantidad disponible.
- **CA-07:** El sistema debe reflejar las entradas y salidas de inventario registradas.
- **CA-08:** El sistema debe mostrar correctamente los artículos que tengan stock igual a cero.
- **CA-09:** El sistema debe identificar los artículos que se encuentren bajo el stock mínimo configurado, cuando corresponda.
- **CA-10:** El usuario debe poder consultar la disponibilidad de un mismo artículo en diferentes anexos.
- **CA-11:** Si una búsqueda no encuentra resultados, el sistema debe mostrar un mensaje informativo.
- **CA-12:** Los usuarios sin permisos no deben poder acceder a la consulta de stock.
- **CA-13:** La consulta de existencias no debe modificar las cantidades almacenadas.
- **CA-14:** El stock mostrado debe corresponder a los movimientos de inventario registrados y confirmados en la base de datos.

###

### HU-11 — Gestión de medicamentos

Fuente: [HU-11 Gestión de medicamentos](https://trello.com/c/Mqh9xcl7).

**Historia de usuario:**

Como encargado de farmacia, quiero registrar, editar y consultar medicamentos para mantener actualizado el catálogo farmacéutico y facilitar su administración dentro del CESFAM San Pedro.

**Descripción:**

Desarrollar una funcionalidad dentro del módulo de Farmacia que permita administrar los medicamentos registrados en el sistema mediante formularios de creación, edición y consulta.

Cada medicamento deberá contar con información como nombre, principio activo, concentración, forma farmacéutica, presentación, requisito de receta médica y estado (activo o inactivo).

Los medicamentos estarán relacionados con los artículos del inventario general, permitiendo mantener un catálogo centralizado y facilitar el control de sus existencias.

**Checklist – Tareas de desarrollo**

- Crear el modelo de medicamentos en la base de datos.
- Relacionar los medicamentos con los artículos del inventario.
- Crear formulario para registrar medicamentos.
- Implementar validaciones de campos obligatorios.
- Desarrollar listado de medicamentos registrados.
- Implementar búsqueda y consulta de medicamentos.
- Crear vista de detalle de cada medicamento.
- Implementar edición de información de medicamentos.
- Permitir activar o desactivar medicamentos.
- Configurar permisos para el encargado de farmacia.
- Realizar pruebas de creación, edición y consulta.

**Criterios de aceptación**

- El encargado de farmacia puede registrar nuevos medicamentos.
- El sistema valida la información obligatoria antes de guardar.
- Los medicamentos quedan almacenados correctamente en la base de datos.
- Se puede consultar y editar la información de medicamentos existentes.
- Cada medicamento está asociado a un artículo del inventario.
- Los usuarios sin autorización no pueden modificar medicamentos.

**Resultado esperado:**

Disponer de una gestión de medicamentos funcional, que permita mantener un catálogo farmacéutico actualizado, organizado y relacionado con el inventario del establecimiento.

### HU-12 — Entradas de farmacia

Fuente: [HU-12 Registro de entradas](https://trello.com/c/scWoghNd).

**Historia de usuario:**

Como encargado de farmacia, quiero registrar las entradas de medicamentos para mantener actualizado el stock disponible y asegurar la trazabilidad de los productos que ingresan a la farmacia del CESFAM San Pedro.

**Descripción:**

Desarrollar una funcionalidad dentro del módulo de Farmacia que permita registrar el ingreso de medicamentos al inventario, actualizando automáticamente las existencias de la ubicación correspondiente.

El sistema permitirá seleccionar el medicamento, ingresar la cantidad recibida, registrar la fecha de ingreso y asociar el movimiento al usuario responsable.

Cada entrada deberá quedar almacenada en la base de datos, permitiendo consultar posteriormente los movimientos realizados y mantener un control de los medicamentos recibidos.

**Checklist – Tareas de desarrollo**

- Crear formulario para registrar entradas de medicamentos.
- Incorporar selección del medicamento registrado.
- Permitir ingresar la cantidad recibida.
- Validar que la cantidad ingresada sea mayor que cero.
- Identificar la ubicación o farmacia que recibe el medicamento.
- Registrar la fecha y el usuario responsable de la entrada.
- Guardar el movimiento en la base de datos.
- Actualizar automáticamente el stock de la ubicación correspondiente.
- Integrar el registro con el historial de movimientos de Farmacia.
- Mostrar mensaje de confirmación al registrar la entrada.
- Configurar permisos para usuarios autorizados.
- Realizar pruebas funcionales del registro y actualización de stock.

**Criterios de aceptación**

- El encargado de farmacia puede registrar entradas de medicamentos.
- El sistema permite seleccionar únicamente medicamentos válidos y activos.
- No se permiten cantidades iguales o menores que cero.
- Cada entrada queda asociada a una ubicación y al usuario responsable.
- El stock se incrementa correctamente al registrar una entrada.
- El movimiento queda almacenado para su posterior consulta.
- El sistema evita registrar movimientos incompletos o duplicados por errores de procesamiento.
- Los usuarios sin permisos no pueden registrar entradas.

**Resultado esperado:**

Contar con una funcionalidad que permita registrar de manera segura las entradas de medicamentos, actualizar automáticamente las existencias y mantener un historial de los movimientos realizados, asegurando un control organizado y trazable del inventario farmacéutico.

### HU-13 — Salidas y entregas

Fuente: [HU-13 Salidas y entregas de medicamentos](https://trello.com/c/qiHCpeZ2).

**Módulo:** Farmacia
**Sprint:** 3
**Prioridad:** Alta
**Rol responsable:** Encargado de Farmacia

### Historia de usuario

Como **Encargado de Farmacia**, quiero registrar las salidas y entregas de medicamentos a pacientes o anexos del CESFAM, para mantener actualizado el stock disponible, evitar entregas superiores a las existencias y garantizar la trazabilidad de cada movimiento.

### Descripción de la funcionalidad

Se desarrollará una funcionalidad que permita al encargado de farmacia registrar las salidas de medicamentos, indicando el medicamento, cantidad entregada, fecha, ubicación de origen y destinatario cuando corresponda.

El sistema deberá verificar automáticamente la disponibilidad del medicamento antes de confirmar la operación, descontar las unidades entregadas del stock correspondiente y almacenar el movimiento en el historial de farmacia.

### Checklist de tareas

- Crear formulario de registro de salidas y entregas.
- Permitir seleccionar el medicamento y la cantidad.
- Seleccionar el anexo o ubicación de origen.
- Validar que exista stock suficiente.
- Registrar los datos del destinatario cuando corresponda.
- Descontar automáticamente las existencias del stock correspondiente.
- Registrar fecha, usuario responsable y detalle del movimiento.
- Incorporar las salidas al historial independiente de farmacia.
- Mostrar mensajes de confirmación o error.
- Realizar pruebas de funcionamiento y validación de stock.

### Criterios de aceptación

1. El encargado de farmacia puede registrar una salida seleccionando el medicamento y la cantidad.
2. El sistema verifica que exista stock suficiente antes de confirmar la entrega.
3. No se permiten salidas con cantidades negativas, iguales a cero o superiores al stock disponible.
4. Al registrar una salida válida, el stock se actualiza automáticamente en el anexo correspondiente.
5. Cada movimiento queda registrado en el historial de farmacia, identificando fecha, medicamento, cantidad y usuario responsable.
6. El sistema permite registrar un destinatario cuando la entrega lo requiera.
7. Si ocurre un error durante la operación, no se descuenta stock ni se registra una entrega incompleta.
8. Solo los usuarios autorizados pueden registrar salidas de medicamentos.

### HU-14 — Historial de farmacia

Fuente: [HU-14 Historial independiente de Farmacia](https://trello.com/c/yZ1hTW4d).

**Módulo:** Farmacia
**Sprint:** 3
**Prioridad:** Alta
**Rol responsable:** Administrador

### Historia de usuario

Como **Administrador**, quiero consultar el historial de movimientos farmacéuticos, para supervisar las entradas, salidas y traslados de medicamentos, identificar a los usuarios responsables y garantizar la trazabilidad de las operaciones realizadas en el CESFAM San Pedro.

### Descripción de la funcionalidad

Se implementará un historial independiente para el módulo de Farmacia, que permita registrar y consultar todos los movimientos de medicamentos realizados en el sistema.

Cada movimiento deberá almacenar información como el medicamento involucrado, tipo de operación, cantidad, fecha, usuario responsable y anexo correspondiente.

El administrador podrá consultar estos registros mediante una interfaz que incorpore filtros de búsqueda, facilitando la supervisión del inventario farmacéutico y la identificación de movimientos realizados.

### Checklist de tareas

- Definir el modelo de historial de movimientos farmacéuticos.
- Registrar automáticamente el usuario responsable de cada movimiento.
- Almacenar la fecha y hora de cada operación.
- Registrar el tipo de movimiento: entrada, salida o traslado.
- Guardar el medicamento y la cantidad involucrada.
- Registrar el anexo de origen y destino cuando corresponda.
- Integrar el historial con las operaciones del módulo Farmacia.
- Crear una vista para consultar el historial de movimientos.
- Incorporar filtros por fecha, medicamento, tipo de movimiento y usuario responsable.
- Restringir el acceso a usuarios autorizados.
- Realizar pruebas de funcionamiento y permisos.

### Criterios de aceptación

1. El sistema registra automáticamente cada movimiento farmacéutico realizado correctamente.
2. Cada registro identifica el medicamento, tipo de movimiento, cantidad, fecha y usuario responsable.
3. Los traslados permiten identificar el anexo de origen y destino.
4. El administrador puede consultar el historial completo desde el módulo Farmacia.
5. El sistema permite filtrar los movimientos por fecha, medicamento, tipo de operación y responsable.
6. Los registros históricos no pueden ser modificados ni eliminados por usuarios sin autorización.
7. Los movimientos rechazados por stock insuficiente no se registran como operaciones completadas.
8. Solo los usuarios con permisos correspondientes pueden acceder al historial.

### HU-15 — Stock independiente

Fuente: [HU-15 Stock independiente por anexo](https://trello.com/c/jLSybxmL).

**Módulo:** Inventario General y Farmacia
**Sprint:** 3
**Prioridad:** Alta
**Rol responsable:** Encargado de Inventario

### Historia de usuario

Como **Encargado de Inventario**, quiero consultar las existencias de artículos y medicamentos según su ubicación dentro del CESFAM y sus anexos, para mantener un control independiente del stock, evitar inconsistencias y garantizar que los movimientos se registren correctamente en cada ubicación.

### Descripción de la funcionalidad

Se implementará una funcionalidad que permita consultar y controlar las existencias de artículos y medicamentos según su ubicación dentro del CESFAM San Pedro.

El sistema deberá integrar los módulos de Inventario General y Farmacia, manteniendo un control independiente de las cantidades disponibles en cada anexo.

Además, deberá permitir verificar que las entradas, salidas y traslados actualicen correctamente las existencias de cada ubicación, evitando duplicaciones, pérdidas de información o descuentos incorrectos.

### Checklist de tareas

- Validar las ubicaciones y anexos registrados en el sistema.
- Integrar el control de existencias de Farmacia con Inventario General.
- Mantener el stock independiente para cada ubicación.
- Crear o verificar la consulta de existencias por anexo.
- Permitir identificar artículos y medicamentos según su ubicación.
- Verificar que las entradas aumenten el stock de la ubicación correspondiente.
- Verificar que las salidas descuenten únicamente el stock disponible en su ubicación.
- Controlar los traslados entre anexos, descontando del origen y aumentando en el destino.
- Evitar movimientos que generen existencias negativas.
- Realizar pruebas de consistencia entre ambos módulos.

### Criterios de aceptación

1. El encargado de inventario puede consultar las existencias disponibles por ubicación o anexo.
2. El sistema muestra correctamente las cantidades disponibles de cada artículo o medicamento.
3. Las existencias de una ubicación son independientes de las registradas en otros anexos.
4. Los movimientos de Farmacia se integran correctamente con el control de existencias, sin duplicar registros.
5. Las entradas aumentan únicamente el stock de la ubicación seleccionada.
6. Las salidas descuentan existencias solo de la ubicación correspondiente.
7. Los traslados actualizan correctamente las cantidades del anexo de origen y destino.
8. El sistema impide realizar movimientos superiores al stock disponible.
9. Las consultas muestran información actualizada después de cada movimiento.

### HU-16* — Pacientes y entregas

Fuente: [registrar pacientes y entrega de medicamentos](https://trello.com/c/7TQ4DS8r).

**Nombre:** Registro de pacientes y entrega de medicamentos

**Módulo:** Gestión de Farmacia
**Responsable:** Encargado de Farmacia
**Prioridad:** Alta
**Estado:** Pendiente de desarrollo

### Descripción

Como **Encargado de Farmacia**, quiero registrar pacientes y gestionar la entrega de medicamentos, para mantener un control de los medicamentos entregados, identificar a los pacientes beneficiarios y asegurar la trazabilidad de cada entrega realizada en el CESFAM San Pedro.

### Funcionalidades

- Registrar pacientes con sus datos básicos (RUT, nombre y apellidos).
- Consultar pacientes previamente registrados.
- Buscar pacientes mediante su RUT.
- Seleccionar los medicamentos que serán entregados.
- Registrar la cantidad entregada de cada medicamento.
- Asociar cada entrega al paciente correspondiente.
- Descontar automáticamente los medicamentos del stock del anexo correspondiente.
- Registrar la fecha, hora y funcionario responsable de la entrega.
- Consultar el historial de medicamentos entregados a cada paciente.

### Criterios de aceptación

1. El sistema permite registrar pacientes sin duplicar su RUT.
2. El encargado de farmacia puede buscar y seleccionar pacientes registrados.
3. El sistema permite registrar uno o varios medicamentos en una misma entrega.
4. El sistema valida que exista stock suficiente antes de confirmar una entrega.
5. Al confirmar la entrega, el stock se descuenta automáticamente del anexo correspondiente.
6. Cada entrega queda asociada al paciente, al funcionario responsable y a la fecha y hora.
7. El sistema mantiene un historial de entregas para su posterior consulta.
8. Los usuarios sin permisos de farmacia no pueden registrar entregas.
9. Si ocurre un error durante el registro, el sistema evita descuentos parciales de stock.

### Tareas de desarrollo

- Crear modelo para el registro de pacientes.
- Implementar formulario de registro y búsqueda de pacientes.
- Crear formulario para registrar entregas de medicamentos.
- Integrar las entregas con el stock del módulo Farmacia.
- Implementar validaciones de disponibilidad de medicamentos.
- Registrar automáticamente los movimientos de salida.
- Crear vista de historial de entregas por paciente.
- Aplicar permisos según los roles del sistema.
- Realizar pruebas funcionales y de integración.

### Evidencias esperadas

- Capturas del formulario de registro de pacientes.
- Capturas del proceso de entrega de medicamentos.
- Registro de movimientos y actualización de stock.
- Historial de entregas asociado a un paciente.
- Resultados de pruebas de validación y permisos.
- Commit de GitHub con la funcionalidad implementada.

### HU-17* — Reportes PDF

Fuente: [Reportes PDF](https://trello.com/c/mf65rdf9).

**Módulo:** Gestión de Requerimientos TI, Inventario y Farmacia
**Responsable:** Administrador y encargados de cada módulo
**Prioridad:** Media
**Estado:** Pendiente

### Descripción

Como **Administrador o Encargado de un módulo**, quiero generar y descargar reportes en formato PDF sobre los registros y movimientos del sistema, para disponer de información organizada, facilitar el seguimiento de las actividades y respaldar la gestión administrativa del CESFAM San Pedro.

### Funcionalidades

- Generar reportes PDF de requerimientos TI, incluyendo estado, prioridad, técnico asignado y fechas.
- Generar reportes PDF del inventario general, incluyendo artículos, cantidades disponibles y stock por anexo.
- Generar reportes PDF de farmacia, incluyendo medicamentos, entradas, salidas y transferencias.
- Generar reportes PDF de entregas de medicamentos a pacientes.
- Filtrar la información por fechas, estado, anexo o tipo de movimiento, según corresponda.
- Incorporar encabezado institucional, fecha de emisión y responsable del reporte.
- Permitir descargar e imprimir los documentos generados.
- Restringir el acceso a los reportes según los permisos del usuario.

### Criterios de aceptación

1. El sistema permite generar reportes PDF desde los módulos correspondientes.
2. Los reportes contienen información actualizada y coherente con los registros de la base de datos.
3. El usuario puede aplicar filtros antes de generar el documento.
4. Cada reporte incluye título, fecha de generación e identificación institucional.
5. Los documentos presentan la información de forma clara y ordenada.
6. Los reportes de inventario y farmacia muestran correctamente las cantidades y movimientos registrados.
7. Los usuarios solo pueden generar reportes correspondientes a sus permisos.
8. Los reportes que contienen datos personales de pacientes solo pueden ser consultados por personal autorizado.
9. El archivo PDF se puede descargar y abrir correctamente, sin errores de formato.

### Tareas de desarrollo

- Definir los tipos de reportes disponibles para cada módulo.
- Implementar la generación de documentos PDF en Django.
- Diseñar las plantillas de reportes con formato institucional.
- Incorporar filtros de búsqueda por fechas, anexos y estados.
- Crear botones para generar y descargar los reportes.
- Integrar los reportes con la información almacenada en MySQL.
- Implementar controles de acceso según los roles.
- Realizar pruebas de generación, descarga y visualización de documentos.

## Orden y refinamiento

El orden de presentación sigue dependencias funcionales (acceso, requerimientos, inventario, farmacia y reportes), no una prioridad aprobada retrospectivamente. Confirmar las tarjetas sin prioridad, sin responsable y las contradicciones de estado. HU-09 y HU-10 dicen «Por asignar» aunque figuran en el plan del Sprint 3. HU-16 y HU-17 tienen texto pendiente pese a estar en Terminado.

## Fuentes

- [Tablero Trello](https://trello.com/b/x6cLRnnY/cesfam-san-pedro) — exportación `x6cLRnnY - cesfam-san-pedro.json`.
- [Repositorio SIGRI](https://github.com/carlosMoya25/CESFAM-SAN-PEDRO) — archivo `Historial_Commits_SIGRI.txt`.
- [Registro de evidencias y limitaciones](08_Registro_Evidencias_Reconstruidas.md).
