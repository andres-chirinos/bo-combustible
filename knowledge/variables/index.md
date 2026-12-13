# Variables Semánticas

* [Identificador de Estación de Servicio (`id_eess`)](id_eess.md) - Clave primaria de estación en las series ANH y su correspondencia con `id_eess_saldo`.
* [Código de Producto ANH (`id_producto_abs`)](id_producto_abs.md) - Clasificación numérica de combustibles líquidos (`0` a `3`) en las fuentes activas de la ANH.
* [Saldo Disponible en Litros (`saldo_litros`)](saldo_litros.md) - Volumen continuo disponible en tanques de la estación de servicio según el portal de Abastecimiento ANH.
* [Estado Cualitativo de Saldo (`saldo_estado`)](saldo_estado.md) - Nivel cualitativo discreto (`bajo`, `medio`, `alto`) reportado en las series ANH.
* [Código Departamental (`departamento_id`)](departamento_id.md) - Identificador numérico del departamento de Bolivia (`1` a `9`, equivalente a INE DPA `01`..`09`).
* [Código de Distrito Comercial YPFB (`distrito_codigo`)](distrito_codigo.md) - Sigla alfabética de tres letras que identifica cada distrito o zona comercial de YPFB.
* [Cantidad Despachada (`cantidad_despachada`)](cantidad_despachada.md) - Volumen efectivo despachado en litros por camión cisterna desde planta de almacenaje YPFB.
* [Volumen Programado (`volumen_programado`)](volumen_programado.md) - Cuota de combustible en litros nominada y programada para entrega a una estación de servicio por YPFB.

## Schema Index

| Resource | Column | Type | Local Variable | Relation |
| :--- | :--- | :--- | :--- | :--- |
| `classification` | `code` | `string` | — | — |
| `classification` | `label` | `string` | — | — |
| `classification` | `notes` | `string` | — | — |
| `classification` | `parent_code` | `string` | — | — |
| `classification` | `valid_from` | `date` | — | — |
| `classification` | `valid_to` | `date` | — | — |
| `departamentos` | `code` | `string` | — | — |
| `departamentos` | `label` | `string` | — | — |
| `departamentos` | `notes` | `string` | — | — |
| `departamentos` | `parent_code` | `string` | — | — |
| `departamentos` | `valid_from` | `date` | — | — |
| `departamentos` | `valid_to` | `date` | — | — |
| `distritos_ypfb` | `distrito_codigo` | `string` | — | — |
| `distritos_ypfb` | `distrito_id` | `integer` | — | — |
| `distritos_ypfb` | `distrito_nombre` | `string` | — | — |
| `distritos_ypfb` | `notes` | `string` | — | — |
| `distritos_ypfb` | `valid_from` | `date` | — | — |
| `distritos_ypfb` | `valid_to` | `date` | — | — |
| `estaciones` | `direccion` | `string` | — | — |
| `estaciones` | `id_departamento` | `integer` | — | — |
| `estaciones` | `id_eess_saldo` | `integer` | — | — |
| `estaciones` | `id_entidad` | `number` | — | — |
| `estaciones` | `latitud` | `number` | — | — |
| `estaciones` | `longitud` | `number` | — | — |
| `estaciones` | `nombreEstacion` | `string` | — | — |
| `estados_saldo` | `code` | `string` | — | — |
| `estados_saldo` | `label` | `string` | — | — |
| `estados_saldo` | `notes` | `string` | — | — |
| `estados_saldo` | `parent_code` | `string` | — | — |
| `estados_saldo` | `valid_from` | `date` | — | — |
| `estados_saldo` | `valid_to` | `date` | — | — |
| `productos_anh` | `code` | `string` | — | — |
| `productos_anh` | `label` | `string` | — | — |
| `productos_anh` | `notes` | `string` | — | — |
| `productos_anh` | `parent_code` | `string` | — | — |
| `productos_anh` | `valid_from` | `date` | — | — |
| `productos_anh` | `valid_to` | `date` | — | — |
| `saldos_abastecimiento` | `con_venta` | `boolean` | — | — |
| `saldos_abastecimiento` | `departamento_id` | `integer` | [departamento_id.md](departamento_id.md) | `dct:conformsTo` -> `/classifications/departamentos.md` |
| `saldos_abastecimiento` | `despacho_en_curso` | `boolean` | — | — |
| `saldos_abastecimiento` | `direccion` | `string` | — | — |
| `saldos_abastecimiento` | `fecha_actualizacion` | `datetime (date-time)` | — | — |
| `saldos_abastecimiento` | `fecha_actualizacion_sistema` | `datetime (date-time)` | — | — |
| `saldos_abastecimiento` | `fecha_hora_despacho` | `datetime (date-time)` | — | — |
| `saldos_abastecimiento` | `fecha_ultima_venta` | `datetime (date-time)` | — | — |
| `saldos_abastecimiento` | `id_eess` | `integer` | [id_eess.md](id_eess.md) | — |
| `saldos_abastecimiento` | `id_producto_abs` | `integer` | [id_producto_abs.md](id_producto_abs.md) | `dct:conformsTo` -> `/classifications/productos_anh.md` |
| `saldos_abastecimiento` | `lat` | `number` | — | — |
| `saldos_abastecimiento` | `lng` | `number` | — | — |
| `saldos_abastecimiento` | `nombre` | `string` | — | — |
| `saldos_abastecimiento` | `saldo_estado` | `string` | — | — |
| `saldos_abastecimiento` | `saldo_litros` | `number` | [saldo_litros.md](saldo_litros.md) | — |
| `saldos_abastecimiento` | `seguimiento_id` | `string` | — | — |
| `saldos_abastecimiento` | `zona` | `string` | — | — |
| `saldos_discretos` | `con_venta` | `boolean` | — | — |
| `saldos_discretos` | `despacho_en_curso` | `boolean` | — | — |
| `saldos_discretos` | `fecha_actualizacion` | `datetime (date-time)` | — | — |
| `saldos_discretos` | `fecha_actualizacion_sistema` | `datetime (date-time)` | — | — |
| `saldos_discretos` | `fecha_hora_despacho` | `datetime (date-time)` | — | — |
| `saldos_discretos` | `fecha_ultima_venta` | `datetime (date-time)` | — | — |
| `saldos_discretos` | `id_eess` | `integer` | — | — |
| `saldos_discretos` | `id_producto_abs` | `integer` | — | — |
| `saldos_discretos` | `saldo_estado` | `string` | [saldo_estado.md](saldo_estado.md) | `dct:conformsTo` -> `/classifications/estados_saldo.md` |
| `saldos_historicos` | `fecha_actualizacion` | `datetime (date-time)` | — | — |
| `saldos_historicos` | `fecha_ultima_venta` | `datetime (date-time)` | — | — |
| `saldos_historicos` | `id_eess` | `integer` | — | — |
| `saldos_historicos` | `id_producto_bsa` | `integer` | — | — |
| `saldos_historicos` | `saldo_bsa` | `number` | — | — |
| `saldos_historicos` | `saldo_octano` | `number` | — | — |
| `saldos_historicos` | `saldo_planta` | `number` | — | — |
| `ypfb_despachos` | `ambito` | `string` | — | — |
| `ypfb_despachos` | `cantidad_despachada` | `number` | [cantidad_despachada.md](cantidad_despachada.md) | — |
| `ypfb_despachos` | `cliente` | `string` | — | — |
| `ypfb_despachos` | `despacho_confirmado` | `boolean` | — | — |
| `ypfb_despachos` | `distrito_codigo` | `string` | [distrito_codigo.md](distrito_codigo.md) | `dct:conformsTo` -> `/classifications/distritos_ypfb.md` |
| `ypfb_despachos` | `distrito_id` | `integer` | — | — |
| `ypfb_despachos` | `distrito_nombre` | `string` | — | — |
| `ypfb_despachos` | `estacion` | `string` | — | — |
| `ypfb_despachos` | `familia` | `string` | — | — |
| `ypfb_despachos` | `familia_codigo` | `string` | — | — |
| `ypfb_despachos` | `fecha_captura` | `datetime (date-time)` | — | — |
| `ypfb_despachos` | `fecha_datos` | `date` | — | — |
| `ypfb_despachos` | `fecha_despacho_difiere_de_programado` | `boolean` | — | — |
| `ypfb_despachos` | `fecha_despacho_efectivo` | `date` | — | — |
| `ypfb_despachos` | `fecha_despacho_efectivo_hora` | `datetime (date-time)` | — | — |
| `ypfb_despachos` | `fecha_despacho_programado` | `date` | — | — |
| `ypfb_despachos` | `gps` | `boolean` | — | — |
| `ypfb_despachos` | `grupo` | `string` | — | — |
| `ypfb_despachos` | `placa_despacho` | `string` | — | — |
| `ypfb_despachos` | `producto_despachado` | `string` | — | — |
| `ypfb_despachos` | `producto_general` | `string` | — | — |
| `ypfb_despachos` | `unidad` | `string` | — | — |
| `ypfb_programacion` | `atendida` | `boolean` | — | — |
| `ypfb_programacion` | `canal` | `string` | — | — |
| `ypfb_programacion` | `cliente` | `string` | — | — |
| `ypfb_programacion` | `distrito_codigo` | `string` | — | — |
| `ypfb_programacion` | `distrito_id` | `integer` | — | — |
| `ypfb_programacion` | `distrito_nombre` | `string` | — | — |
| `ypfb_programacion` | `familia` | `string` | — | — |
| `ypfb_programacion` | `familia_codigo` | `string` | — | — |
| `ypfb_programacion` | `fecha_captura` | `datetime (date-time)` | — | — |
| `ypfb_programacion` | `fecha_datos` | `date` | — | — |
| `ypfb_programacion` | `grupo` | `string` | — | — |
| `ypfb_programacion` | `producto` | `string` | — | — |
| `ypfb_programacion` | `producto_general` | `string` | — | — |
| `ypfb_programacion` | `volumen_programado` | `number` | [volumen_programado.md](volumen_programado.md) | — |
| `ypfb_resumen` | `distrito_codigo` | `string` | — | — |
| `ypfb_resumen` | `distrito_id` | `integer` | — | — |
| `ypfb_resumen` | `distrito_nombre` | `string` | — | — |
| `ypfb_resumen` | `fecha_captura` | `datetime (date-time)` | — | — |
| `ypfb_resumen` | `fecha_datos` | `date` | — | — |
| `ypfb_resumen` | `litros_despachados` | `number` | — | — |
| `ypfb_resumen` | `litros_pendientes_confirmacion` | `number` | — | — |
| `ypfb_resumen` | `litros_programados` | `number` | — | — |
| `ypfb_resumen` | `producto_general` | `string` | — | — |
