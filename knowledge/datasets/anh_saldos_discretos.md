---
type: Dataset
title: "Saldos Cualitativos Discretos (API Móvil v2 ANH)"
description: "Serie semanal de capturas horarias con niveles cualitativos de combustible (bajo, medio, alto), actividad de ventas y despachos en curso obtenida desde la API móvil v2 de la ANH."
resource: "https://github.com/sociedatos/bo-combustible"
tags:
  - combustibles
  - anh
  - saldos-discretos
  - bolivia
  - "TLP:CLEAR"
status: stable
generated:
  by: "bo-combustible-etl/0.3"
  at: "2026-12-13T04:30:00Z"
sources:
  - id: anh-mobile-v2
    resource: "https://vsr11vpr08m22gb.anh.gob.bo:9443/WSMobile/v2/estaciones/9ADE86E5A083423EBE50C051F4DB9778"
    title: "API Móvil v2 de Estaciones — Agencia Nacional de Hidrocarburos (ANH)"
  - id: contrato-dp
    resource: /datasets/datapackage.yaml
    title: "Data Package Frictionless v2.0 de bo-combustible"
x-odkn:
  labels:
    pref_label:
      es: "Saldos Cualitativos Discretos (API Móvil v2 ANH)"
      en: "Qualitative Discrete Fuel Stock States (ANH Mobile API v2)"
    alt_label:
      es:
        - "Saldos discretos ANH v2"
      en:
        - "ANH Discrete Stock Series"
  coverage:
    temporal:
      start: "2026-08-20"
      end: "2026-12-12"
      accrual_periodicity: PT1H
    spatial_bbox:
      - -69.1235
      - -22.7395
      - -57.7126
      - -10.8149
  metadata:
    - path: /datasets/datapackage.yaml
      sha256: "19f398a004baa92d2b69c91ba87c351f1fe8495889961d037c6094499c49edf0"
      standard: datapackage/2.0
      format: yaml
      license: CC-BY-4.0
  contracts:
    - path: /datasets/saldos_discretos.schema.json
      sha256: "dd47e3b63676cf741ed167f3b27bdd8fe8a2d6726c4c1da306a3419fe419b7bd"
      standard: tableschema/2.0
      format: json
      title: "Table Schema v2.0 de saldos_discretos (9 columnas)"
  distributions:
    - ref: "https://raw.githubusercontent.com/sociedatos/bo-combustible/main/data_discrete/202649.csv"
      sha256: "3e89507922237bf7bd93e2e7d00fb2e87824266c47663ea9e68702bddd71f408"
      byte_size: 1069166
      media_type: text/csv
      format: csv
      title: "Última partición semanal de saldos discretos ANH v2 (CSV)"
  lineage:
    - relation: prov:wasDerivedFrom
      ref: "https://vsr11vpr08m22gb.anh.gob.bo:9443/WSMobile/v2/estaciones/9ADE86E5A083423EBE50C051F4DB9778"
      repository: "https://github.com/sociedatos/bo-combustible"
      engine: python-pandas
      job: anh-discrete
  relations:
    - predicate: dct:spatial
      ref: wd:Q750
    - predicate: skos:related
      path: /datasets/anh_abastecimiento.md
    - predicate: skos:related
      path: /rules/particionado_semanal_y_fechas.md
---

# Saldos Cualitativos Discretos (API Móvil v2 ANH)

Serie activa que registra desde el 20 de agosto de 2026 (semana `202633` en adelante) los estados cualitativos de combustible en surtidores (`bajo`, `medio`, `alto`) publicados por la API móvil v2 de la ANH tras la descontinuación de los saldos volumétricos en la API v1.[^anh-mobile-v2] El esquema completo de sus nueve columnas se mantiene en [datapackage.yaml](datapackage.yaml)[^contrato-dp] y [saldos_discretos.schema.json](saldos_discretos.schema.json).

## Cobertura y Uso Analítico

- **Particionado y continuidad:** Almacenado por semana en `data_discrete/{YYYYWW}.csv` con el flujo independiente `anh-discrete`. Nótese que la semana `202647` no cuenta con archivo debido a una caída del antiguo flujo acoplado (ver [Particionado Semanal y Fechas](../rules/particionado_semanal_y_fechas.md) y [Fuentes Independientes](../rules/fuentes_independientes.md)).
- **Variables y clasificaciones:** Vinculado a [Identificador de Estación (`id_eess`)](../variables/id_eess.md), [Código de Producto ANH (`id_producto_abs`)](../variables/id_producto_abs.md), [Estado Cualitativo de Saldo (`saldo_estado`)](../variables/saldo_estado.md), [Productos de Combustible ANH](../classifications/productos_anh.md) y [Estados Cualitativos de Saldo ANH](../classifications/estados_saldo.md).
- **Enriquecimiento geográfico:** Como esta tabla no incluye coordenadas ni departamento, debe cruzarse por `id_eess = id_eess_saldo` contra el catálogo `estaciones` documentado en [Saldos y Catálogo de Estaciones (ANH)](anh_abastecimiento.md) (ver [Deduplicación e Identificadores](../rules/deduplicacion_y_identificadores.md)).

[^anh-mobile-v2]: Servicio móvil v2 de consulta de estaciones de la ANH.
[^contrato-dp]: Descriptor Frictionless Data Package v2.0 `datasets/datapackage.yaml`.
