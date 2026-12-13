---
type: Rule
title: "Deduplicación e Identificadores entre Fuentes"
description: "Regla metodológica que documenta las llaves de deduplicación de cada extractor, la equivalencia entre id_eess e id_eess_saldo, la nulabilidad de id_entidad y las precauciones al cruzar estaciones entre YPFB y ANH."
tags:
  - deduplicacion
  - identificadores
  - calidad-datos
  - cruce-fuentes
  - "TLP:CLEAR"
status: stable
generated:
  by: "bo-combustible-etl/0.3"
  at: "2026-12-13T04:30:00Z"
sources:
  - id: var-id-eess
    resource: /variables/id_eess.md
    title: "Identificador de Estación de Servicio (id_eess)"
  - id: ds-ypfb
    resource: /datasets/ypfb_despachos_programacion.md
    title: "Despachos, Programación y Resumen Distrital (YPFB)"
x-odkn:
  labels:
    pref_label:
      es: "Deduplicación e Identificadores entre Fuentes"
      en: "Deduplication Keys and Cross-Source Station Identifiers"
  relations:
    - predicate: skos:related
      path: /variables/id_eess.md
    - predicate: skos:related
      path: /datasets/anh_abastecimiento.md
    - predicate: skos:related
      path: /datasets/ypfb_despachos_programacion.md
---

# Deduplicación e Identificadores entre Fuentes

## 1. Llaves de Deduplicación por Extractor

- **ANH Abastecimiento (`saldos_abastecimiento`):** Cada ejecución horaria (`update/update_abastecimiento.py`) deduplica dentro del snapshot por `(id_eess, id_producto_abs)` conservando el último registro (`keep="last"`) y luego anexa (`append`) el snapshot al archivo semanal `{YYYYWW}.csv`. Por ello, una misma estación aparece múltiples veces a lo largo de la semana con distintas marcas `fecha_actualizacion`.
- **ANH Discreto (`saldos_discretos`):** Cada ejecución horaria (`update/update.py`) anexa directamente el snapshot al archivo semanal `{YYYYWW}.csv` sin deduplicación intra-snapshot; en análisis posteriores conviene deduplicar por `(fecha_actualizacion, id_eess, id_producto_abs)` si existieran filas repetidas en una captura.
- **Catálogo de estaciones (`stations.csv`):** Se actualiza en modo *upsert* por `id_eess_saldo` (`keep="first"`), preservando atributos históricos (`id_entidad`) y añadiendo únicamente estaciones nuevas.
- **YPFB (`data_ypfb/`):** Cada archivo semanal se reescribe deduplicando con `keep="last"` según las llaves operativas:[^ds-ypfb]
  - `ypfb_despachos`: `(fecha_datos, placa_despacho, cliente, producto_despachado, fecha_despacho_efectivo_hora)`
  - `ypfb_programacion`: `(fecha_datos, distrito_id, cliente, producto)`
  - `ypfb_resumen`: `(fecha_datos, distrito_id, producto_general)`

## 2. Identificadores ANH (`id_eess`, `id_eess_saldo`, `id_entidad`)

- `id_eess` en `saldos_abastecimiento`, `saldos_discretos` y `saldos_historicos` corresponde 1:1 con `id_eess_saldo` en `stations.csv`.[^var-id-eess]
- En `stations.csv`, el campo `id_entidad` es opcional/nullable porque las estaciones agregadas desde el portal de Abastecimiento no publican ese código; al concatenar valores nulos en `pandas`, la columna se serializa como decimal flotante (p. ej. `7692.0`). No use `id_entidad` como clave de unión primaria ni asuma parseo estricto como entero sin limpiar decimales `.0` y nulos.

## 3. Cruce entre Estaciones YPFB y ANH

- YPFB no expone `id_eess`; únicamente reporta cadenas de texto (`cliente` y `estacion`) con abreviaturas y signos de puntuación variables (p. ej. `EST. DE SERV. "..."` frente a `ESTACION DE SERVICIO ...`).
- Todo enlace entre YPFB y ANH requiere normalización textual (mayúsculas, remoción de comillas, siglas `S.R.L.`, `LTDA`, `E.S.`) y acotación geográfica por departamento/distrito comercial, verificando manualmente empates o razones sociales compartidas.

[^var-id-eess]: Definición semántica `variables/id_eess.md`.
[^ds-ypfb]: Dataset mayorista `datasets/ypfb_despachos_programacion.md`.
