---
type: Dataset
title: "Saldos y Catálogo de Estaciones (Portal Abastecimiento ANH)"
description: "Capturas horarias de saldos continuos en litros, estado cualitativo, ventas activas y catálogo georreferenciado de estaciones de servicio extraídos del portal de Abastecimiento de la ANH."
resource: "https://github.com/sociedatos/bo-combustible"
tags:
  - combustibles
  - anh
  - abastecimiento
  - estaciones
  - bolivia
  - "TLP:CLEAR"
status: stable
generated:
  by: "bo-combustible-etl/0.3"
  at: "2026-12-13T04:30:00Z"
sources:
  - id: anh-portal
    resource: "https://abastecimiento.prod.anh.gob.bo"
    title: "Portal de Abastecimiento de Combustibles — Agencia Nacional de Hidrocarburos (ANH)"
  - id: contrato-dp
    resource: /datasets/datapackage.yaml
    title: "Data Package Frictionless v2.0 de bo-combustible"
x-odkn:
  labels:
    pref_label:
      es: "Saldos y Catálogo de Estaciones (Portal Abastecimiento ANH)"
      en: "Fuel Balances and Station Directory (ANH Supply Portal)"
    alt_label:
      es:
        - "Saldos continuos ANH Abastecimiento"
        - "Directorio de estaciones de servicio ANH"
      en:
        - "ANH Continuous Fuel Stock Snapshots"
  coverage:
    temporal:
      start: "2026-10-01"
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
    - path: /datasets/saldos_abastecimiento.schema.json
      sha256: "ef16de4447174753637f844400a75def6b6ccc92ba22731281fa0d6a1d6cd1d8"
      standard: tableschema/2.0
      format: json
      title: "Table Schema v2.0 de saldos_abastecimiento (17 columnas)"
    - path: /datasets/estaciones.schema.json
      sha256: "ed74c949c5db3772717871578b2661d37212be29f2e67193e0a1a98ed040aac3"
      standard: tableschema/2.0
      format: json
      title: "Table Schema v2.0 de estaciones / stations.csv (7 columnas)"
  distributions:
    - ref: "https://raw.githubusercontent.com/sociedatos/bo-combustible/main/data_abastecimiento/202649.csv"
      sha256: "90d68b02feaea4a485850ea997a08dca3afb46ed44a30ba9901cf3eb46772bff"
      byte_size: 2598738
      media_type: text/csv
      format: csv
      title: "Última partición semanal de saldos ANH Abastecimiento (CSV)"
    - ref: "https://raw.githubusercontent.com/sociedatos/bo-combustible/main/stations.csv"
      sha256: "fd27e936b2f0f32097435f51a427ec6dd224c317c9f50fcd182ef79c4416d991"
      byte_size: 76575
      media_type: text/csv
      format: csv
      title: "Catálogo maestro georreferenciado de estaciones de servicio (CSV)"
  lineage:
    - relation: prov:wasDerivedFrom
      ref: "https://abastecimiento.prod.anh.gob.bo/api/estaciones"
      repository: "https://github.com/sociedatos/bo-combustible"
      engine: python-pandas
      job: anh-abastecimiento
  relations:
    - predicate: dct:spatial
      ref: wd:Q750
    - predicate: skos:related
      path: /concepts/estacion_de_servicio.md
    - predicate: skos:related
      path: /rules/particionado_semanal_y_fechas.md
---

# Saldos y Catálogo de Estaciones (Portal Abastecimiento ANH)

Dataset operativo que consolida las capturas horarias de inventario continuo en litros y estado de venta publicadas por el portal de Abastecimiento de la ANH[^anh-portal], junto con el catálogo maestro georreferenciado de estaciones de servicio (`stations.csv`). Las especificaciones estructurales de sus dos recursos (`saldos_abastecimiento` y `estaciones`) se definen bajo el enfoque Contract-First en [datapackage.yaml](datapackage.yaml),[^contrato-dp] [saldos_abastecimiento.schema.json](saldos_abastecimiento.schema.json) y [estaciones.schema.json](estaciones.schema.json).

## Cobertura y Uso Analítico

- **Particionado semanal:** Los archivos de inventario se almacenan en `data_abastecimiento/{YYYYWW}.csv` (ver [Particionado Semanal y Fechas](../rules/particionado_semanal_y_fechas.md)). La distribución declarada apunta a la semana más reciente y es actualizada automáticamente por el flujo independiente `anh-abastecimiento` (ver [Fuentes Independientes](../rules/fuentes_independientes.md)).
- **Variables clave:** [Identificador de Estación (`id_eess`)](../variables/id_eess.md), [Código de Producto ANH (`id_producto_abs`)](../variables/id_producto_abs.md), [Saldo Disponible en Litros (`saldo_litros`)](../variables/saldo_litros.md), [Estado Cualitativo de Saldo (`saldo_estado`)](../variables/saldo_estado.md) y [Código Departamental (`departamento_id`)](../variables/departamento_id.md).
- **Clasificaciones asociadas:** [Departamentos de Bolivia](../classifications/departamentos.md), [Productos de Combustible ANH](../classifications/productos_anh.md) y [Estados Cualitativos de Saldo ANH](../classifications/estados_saldo.md).
- **Reglas y cómputos:** Consulte [Deduplicación e Identificadores](../rules/deduplicacion_y_identificadores.md) para el cruce entre `id_eess`, `id_eess_saldo` y la serialización nullable de `id_entidad`, y ejecute [Distribución de Estaciones por Departamento](../computations/estaciones_por_departamento.md) como consulta de referencia.

[^anh-portal]: Portal público de monitoreo de abastecimiento de la Agencia Nacional de Hidrocarburos (ANH).
[^contrato-dp]: Descriptor Frictionless Data Package v2.0 `datasets/datapackage.yaml`.
