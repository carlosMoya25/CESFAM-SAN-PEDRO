# Casos reales vinculados a historias

Ejecución: 2026-12-13T15:24:13.386946-03:00. Base: `45f734e5dbc5c74d210f65bb9c3e2bc068b6ea4a` más `core/test_trazabilidad.py` local, identificado por SHA-256 en [Resultados.json](Resultados.json).

Los resultados se refieren al código actual ejecutado, no prueban que el commit histórico tuviera el mismo comportamiento ni que se ejecutaran pruebas en la fecha de ese commit.

## HU-01

Parcial: casos ejecutados aprobados; cambio de CA-04 documentado. Inactividad y Google real no ensayados.

- **APROBADA** — [`core.test_trazabilidad.HistoriasBaseTests.test_hu01_login_valido_invalido_y_cierre_de_sesion`](../../../../core/test_trazabilidad.py#L43).
- **APROBADA** — [`core.test_trazabilidad.HistoriasBaseTests.test_hu01_bloqueo_al_tercer_intento_y_configuracion_quince_minutos`](../../../../core/test_trazabilidad.py#L55).

## RBAC

Aprobadas las rutas y roles de los casos enlazados; no acredita todas las combinaciones posibles.

- **APROBADA** — [`core.test_trazabilidad.HistoriasBaseTests.test_hu05_panel_segun_rol`](../../../../core/test_trazabilidad.py#L92).
- **APROBADA** — [`farmacia.tests.PermisosFarmaciaTests.test_roles_autorizados_acceden_a_todas_las_paginas`](../../../../farmacia/tests.py#L55).
- **APROBADA** — [`farmacia.tests.PermisosFarmaciaTests.test_otros_roles_no_pueden_acceder_ni_publicar_directamente`](../../../../farmacia/tests.py#L65).
- **APROBADA** — [`inventario.tests.UsabilidadInventarioTests.test_funcionario_no_puede_consultar_ni_modificar_inventario`](../../../../inventario/tests.py#L282).

## HU-02

Listado propio y acceso ajeno por URL comprobados.

- **APROBADA** — [`core.test_trazabilidad.HistoriasBaseTests.test_hu02_listado_propio_y_detalle_ajeno_rechazado`](../../../../core/test_trazabilidad.py#L66).

## HU-03

Creación válida, autoría, estado inicial e intento inválido comprobados.

- **APROBADA** — [`core.test_trazabilidad.HistoriasBaseTests.test_hu03_hu04_creacion_con_autoria_estado_e_historial`](../../../../core/test_trazabilidad.py#L75).
- **APROBADA** — [`core.test_auditoria.AuditoriaTests.test_formulario_requerimiento_invalido_no_se_confunde_con_finalizado`](../../../../core/test_auditoria.py#L318).

## HU-04

Evento de creación visible y restricciones del detalle comprobados.

- **APROBADA** — [`core.test_trazabilidad.HistoriasBaseTests.test_hu03_hu04_creacion_con_autoria_estado_e_historial`](../../../../core/test_trazabilidad.py#L75).
- **APROBADA** — [`usuarios.test_desvinculacion.DesvinculacionTests.test_panel_y_urls_restringen_detalle_a_responsable_o_administrador`](../../../../usuarios/test_desvinculacion.py#L140).

## HU-05

Acceso de técnico/administrador y rechazo de funcionario comprobados.

- **APROBADA** — [`core.test_trazabilidad.HistoriasBaseTests.test_hu05_panel_segun_rol`](../../../../core/test_trazabilidad.py#L92).
- **APROBADA** — [`usuarios.test_desvinculacion.DesvinculacionTests.test_panel_y_urls_restringen_detalle_a_responsable_o_administrador`](../../../../usuarios/test_desvinculacion.py#L140).

## HU-06

Parcial: doble asignación secuencial comprobada; conflicto simultáneo con bloqueos MySQL pendiente.

- **APROBADA** — [`core.test_trazabilidad.HistoriasBaseTests.test_hu06_segundo_tecnico_no_reasigna_solicitud_ya_tomada`](../../../../core/test_trazabilidad.py#L98).
- **APROBADA** — [`usuarios.test_desvinculacion.DesvinculacionTests.test_tecnico_puede_tomar_pendiente_y_entonces_ver_detalle`](../../../../usuarios/test_desvinculacion.py#L161).

## HU-07

Secuencia de estados, solución, historial y rechazo fuera de orden/rol comprobados.

- **APROBADA** — [`core.test_trazabilidad.HistoriasBaseTests.test_hu07_transiciones_validas_solucion_e_historial`](../../../../core/test_trazabilidad.py#L111).
- **APROBADA** — [`core.test_trazabilidad.HistoriasBaseTests.test_hu07_transicion_fuera_de_orden_no_modifica_estado`](../../../../core/test_trazabilidad.py#L127).
- **APROBADA** — [`usuarios.test_desvinculacion.DesvinculacionTests.test_funcionario_asignado_por_error_no_puede_modificar_solicitudes`](../../../../usuarios/test_desvinculacion.py#L152).

## HU-08

Alta real por POST, código duplicado y catálogo comprobados.

- **APROBADA** — [`core.test_trazabilidad.HistoriasBaseTests.test_hu08_alta_articulo_y_codigo_duplicado_rechazado`](../../../../core/test_trazabilidad.py#L135).
- **APROBADA** — [`inventario.tests.UsabilidadInventarioTests.test_catalogo_busqueda_estado_y_paginacion`](../../../../inventario/tests.py#L261).

## HU-09

Parcial: movimientos y rechazo sin stock aprobados; CA de simultaneidad MySQL no ensayado.

- **APROBADA** — [`inventario.tests.SeparacionFarmaciaTests.test_articulos_comunes_siguen_permitiendo_entrada_y_salida`](../../../../inventario/tests.py#L72).
- **APROBADA** — [`inventario.tests.UsabilidadInventarioTests.test_salida_excesiva_muestra_error_y_no_descuenta`](../../../../inventario/tests.py#L194).
- **APROBADA** — [`inventario.tests.UsabilidadInventarioTests.test_transferencia_actualiza_ambos_saldos_y_muestra_confirmacion`](../../../../inventario/tests.py#L209).
- **APROBADA** — [`inventario.tests.UsabilidadInventarioTests.test_transferencia_a_misma_ubicacion_no_genera_movimiento`](../../../../inventario/tests.py#L218).

## HU-10

Parcial, defecto DT-01: consulta y filtros aprobados; integración con dashboard presenta error.

- **APROBADA** — [`inventario.tests.UsabilidadInventarioTests.test_busqueda_por_codigo_con_ubicacion_y_categoria`](../../../../inventario/tests.py#L161).
- **APROBADA** — [`inventario.tests.UsabilidadInventarioTests.test_stock_bajo_excluye_agotados_en_panel_consulta_y_modelo`](../../../../inventario/tests.py#L168).
- **ERROR** — [`inventario.tests.SeparacionFarmaciaTests.test_panel_separa_saldos_y_advierte_existencias_antiguas`](../../../../inventario/tests.py#L100).

## HU-11

Alta, validación de código y edición sin recepción adicional comprobadas.

- **APROBADA** — [`farmacia.test_recepcion_csv.RegistroManualMedicamentoTests.test_registro_manual_crea_ficha_lote_stock_y_movimiento`](../../../../farmacia/test_recepcion_csv.py#L404).
- **APROBADA** — [`farmacia.test_recepcion_csv.RegistroManualMedicamentoTests.test_codigo_existente_no_modifica_ficha_ni_duplica_stock`](../../../../farmacia/test_recepcion_csv.py#L442).
- **APROBADA** — [`farmacia.test_recepcion_csv.RegistroManualMedicamentoTests.test_editar_ficha_no_genera_recepcion`](../../../../farmacia/test_recepcion_csv.py#L451).

## HU-12

Recepción, suma de existencias, trazabilidad y duplicado comprobados. Ingreso por Bodega Central, no directo al anexo.

- **APROBADA** — [`farmacia.test_recepcion_csv.RecepcionCSVTests.test_registra_catalogo_lote_stock_y_respaldo_en_la_misma_carga`](../../../../farmacia/test_recepcion_csv.py#L59).
- **APROBADA** — [`farmacia.test_recepcion_csv.RecepcionCSVTests.test_nueva_guia_suma_existencias_sin_modificar_la_ficha`](../../../../farmacia/test_recepcion_csv.py#L97).
- **APROBADA** — [`farmacia.test_recepcion_csv.RecepcionCSVTests.test_otro_archivo_con_la_misma_recepcion_no_duplica_stock`](../../../../farmacia/test_recepcion_csv.py#L109).
- **APROBADA** — [`farmacia.tests.PermisosFarmaciaTests.test_encargado_puede_registrar_entrada_por_post`](../../../../farmacia/tests.py#L97).

## HU-13

Descuento, folio, validación de cantidad y rollback comprobados.

- **APROBADA** — [`farmacia.tests.SalidasFarmaciaTests.test_entrega_a_paciente_descuenta_stock_y_guarda_folio_y_destinatario_opcional`](../../../../farmacia/tests.py#L484).
- **APROBADA** — [`farmacia.tests.SalidasFarmaciaTests.test_cantidad_cero_negativa_o_superior_al_stock_no_modifica_saldos`](../../../../farmacia/tests.py#L499).
- **APROBADA** — [`farmacia.tests.SalidasFarmaciaTests.test_error_al_crear_detalle_revierte_stock_y_movimiento`](../../../../farmacia/tests.py#L508).

## HU-14

Filtros por responsable, tipo, ubicación y fecha, y permisos comprobados.

- **APROBADA** — [`farmacia.tests.FiltrosFarmaciaTests.test_historial_filtra_por_usuario_responsable`](../../../../farmacia/tests.py#L295).
- **APROBADA** — [`farmacia.tests.FiltrosFarmaciaTests.test_historial_filtra_tipo_ubicacion_y_fechas_inclusivas`](../../../../farmacia/tests.py#L272).
- **APROBADA** — [`farmacia.tests.FiltrosFarmaciaTests.test_responsable_invalido_no_amplia_resultados_del_historial`](../../../../farmacia/tests.py#L320).
- **APROBADA** — [`farmacia.tests.PermisosFarmaciaTests.test_otros_roles_no_pueden_acceder_ni_publicar_directamente`](../../../../farmacia/tests.py#L65).

## HU-15

Saldos independientes, conservación del total y rollback del traslado comprobados.

- **APROBADA** — [`farmacia.test_traslados.TrasladosFarmaciaTests.test_traslada_mismo_lote_y_preserva_total_respaldo_y_copias_historicas`](../../../../farmacia/test_traslados.py#L112).
- **APROBADA** — [`farmacia.test_traslados.TrasladosFarmaciaTests.test_fallo_despues_de_descontar_revierte_stock_y_movimiento`](../../../../farmacia/test_traslados.py#L187).
- **APROBADA** — [`farmacia.test_traslados.TrasladosFarmaciaTests.test_pantalla_muestra_stock_en_selector_y_saldos_por_anexo`](../../../../farmacia/test_traslados.py#L220).

## HU-16

Parcial, brecha DT-02: se acredita entrega; no existe ficha clínica/registro de pacientes para certificar esa parte de la tarjeta.

- **APROBADA** — [`farmacia.tests.SalidasFarmaciaTests.test_entrega_a_paciente_descuenta_stock_y_guarda_folio_y_destinatario_opcional`](../../../../farmacia/tests.py#L484).
- **APROBADA** — [`farmacia.tests.SalidasFarmaciaTests.test_error_al_crear_detalle_revierte_stock_y_movimiento`](../../../../farmacia/tests.py#L508).
- **APROBADA** — [`farmacia.tests.SalidasFarmaciaTests.test_formulario_paciente_muestra_destinatario_opcional`](../../../../farmacia/tests.py#L528).

## HU-17

Parcial: PDF real abierto con pypdf, filtros TI y permiso Farmacia comprobados. Sin prueba visual, Google real ni cotejo PDF/MySQL de todos los módulos.

- **APROBADA** — [`core.test_trazabilidad.HistoriasBaseTests.test_hu17_pdf_real_respeta_fecha_y_ubicacion`](../../../../core/test_trazabilidad.py#L145).
- **APROBADA** — [`core.test_trazabilidad.HistoriasBaseTests.test_hu17_pdf_farmacia_rechaza_funcionario_y_anonimo`](../../../../core/test_trazabilidad.py#L163).
