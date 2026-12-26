---
type: Dataset
title: Despachos, Programación y Resumen Distrital (YPFB)
description: Registro horario semanal de despachos efectivos de cisternas, nominaciones programadas por estación y balances operativos por distrito comercial extraídos del portal de consulta pública de
  YPFB.
resource: https://github.com/sociedatos/bo-combustible
tags:
- combustibles
- ypfb
- despachos
- programacion
- logistica
- bolivia
- TLP:CLEAR
status: stable
generated:
  by: bo-combustible-etl/0.3
  at: '2026-12-26T20:54:50Z'
sources:
- id: ypfb-consulta
  resource: https://consulta.ypfb.gob.bo/
  title: Sistema de Consulta Pública de Despachos y Programación — YPFB
- id: contrato-dp
  resource: /datasets/datapackage.yaml
  title: Data Package Frictionless v2.0 de bo-combustible
x-odkn:
  labels:
    pref_label:
      es: Despachos, Programación y Resumen Distrital (YPFB)
      en: Wholesale Tanker Dispatches, Nominations, and District Summary (YPFB)
    alt_label:
      es:
      - Despachos mayoristas YPFB
      - Programación de cisternas YPFB
      en:
      - YPFB Wholesale Fuel Logistics Dataset
  coverage:
    temporal:
      start: '2026-09-30'
      end: '2026-12-26'
      accrual_periodicity: PT1H
    spatial_bbox:
    - -69.1235
    - -22.7395
    - -57.7126
    - -10.8149
  metadata:
  - path: /datasets/datapackage.yaml
    sha256: ab0a75db139b86702e02f7895cbe48b39378e6fe85a1016caf28d15c2fff8748
    standard: datapackage/2.0
    format: yaml
    license: CC-BY-4.0
  contracts:
  - path: /datasets/ypfb_despachos.schema.json
    sha256: 2865bba8fa927c4dee65b8acb5615a9da94385b920a4bfbfbd0befbfb60e7d00
    standard: tableschema/2.0
    format: json
    title: Table Schema v2.0 de ypfb_despachos (22 columnas)
  - path: /datasets/ypfb_programacion.schema.json
    sha256: d8478dcff27d35d06affa6c06a5e511c84110f467ee4178ce7024922acac7f67
    standard: tableschema/2.0
    format: json
    title: Table Schema v2.0 de ypfb_programacion (14 columnas)
  - path: /datasets/ypfb_resumen.schema.json
    sha256: e938820833cd10481ee0a3de7b43f663ce4869b13e4d4d0958509b1865ba559d
    standard: tableschema/2.0
    format: json
    title: Table Schema v2.0 de ypfb_resumen (9 columnas)
  distributions:
  - ref: https://raw.githubusercontent.com/sociedatos/bo-combustible/main/data_ypfb/despachos/202651.csv
    sha256: d31ff037e99db28a016f0297b54104047bfba928743aff594bdda61c18ff3217
    byte_size: 1136238
    media_type: text/csv
    format: csv
    title: Última partición semanal de despachos efectivos YPFB (CSV)
  - ref: https://raw.githubusercontent.com/sociedatos/bo-combustible/main/data_ypfb/programacion/202651.csv
    sha256: 0c380f7e843334c7c028a08353eb46648de3a746a5677cd329772b1b00424872
    byte_size: 854670
    media_type: text/csv
    format: csv
    title: Última partición semanal de programación y nominaciones YPFB (CSV)
  - ref: https://raw.githubusercontent.com/sociedatos/bo-combustible/main/data_ypfb/resumen/202651.csv
    sha256: f89e1ec2b17624555982551d13ad9cfa9af4ce87771f59a171f2e7b3a17ce122
    byte_size: 20689
    media_type: text/csv
    format: csv
    title: Última partición semanal de resumen operativo distrital YPFB (CSV)
  lineage:
  - relation: prov:wasDerivedFrom
    ref: https://consulta.ypfb.gob.bo/
    repository: https://github.com/sociedatos/bo-combustible
    engine: python-pandas
    job: ypfb
  relations:
  - predicate: dct:spatial
    ref: wd:Q750
  - predicate: skos:related
    path: /concepts/despacho_mayorista_ypfb.md
  - predicate: skos:related
    path: /classifications/distritos_ypfb.md
---

# Despachos, Programación y Resumen Distrital (YPFB)

Dataset mayorista que captura el bloque JSON embebido (`id="datos-publicos"`) del portal de consulta pública de YPFB[^ypfb-consulta] y lo estructura en tres tablas complementarias descritas en [datapackage.yaml](datapackage.yaml):[^contrato-dp] `ypfb_despachos` ([ypfb_despachos.schema.json](ypfb_despachos.schema.json)), `ypfb_programacion` ([ypfb_programacion.schema.json](ypfb_programacion.schema.json)) y `ypfb_resumen` ([ypfb_resumen.schema.json](ypfb_resumen.schema.json)).

## Cobertura y Uso Analítico

- **Estructura semanal y deduplicación:** Cada sección se particiona en `data_ypfb/{despachos,programacion,resumen}/{YYYYWW}.csv` y se actualiza de manera independiente en el flujo `ypfb`, aplicando deduplicación `keep="last"` por llaves operativas (ver [Deduplicación e Identificadores](../rules/deduplicacion_y_identificadores.md) y [Fuentes Independientes](../rules/fuentes_independientes.md)).
- **Variables y clasificaciones:** Vinculado a [Código de Distrito Comercial YPFB (`distrito_codigo`)](../variables/distrito_codigo.md), [Cantidad Despachada (`cantidad_despachada`)](../variables/cantidad_despachada.md), [Volumen Programado (`volumen_programado`)](../variables/volumen_programado.md) y [Distritos Comerciales de YPFB](../classifications/distritos_ypfb.md).
- **Cómputo de referencia:** Utilice [Balance de Cumplimiento Distrital YPFB](../computations/balance_distrital_ypfb.md) para calcular tasas de ejecución distrital (`litros_despachados / litros_programados`) sobre `ypfb_resumen`.

[^ypfb-consulta]: Portal público de consulta logística de Yacimientos Petrolíferos Fiscales Bolivianos (YPFB).
[^contrato-dp]: Descriptor Frictionless Data Package v2.0 `datasets/datapackage.yaml`.
