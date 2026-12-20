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
  at: '2026-12-20T00:59:59Z'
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
      end: '2026-12-19'
      accrual_periodicity: PT1H
    spatial_bbox:
    - -69.1235
    - -22.7395
    - -57.7126
    - -10.8149
  metadata:
  - path: /datasets/datapackage.yaml
    sha256: bf2604387dbb145e1597690715626f9decf61737883fcaa2c12fa935d8106779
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
  - ref: https://raw.githubusercontent.com/sociedatos/bo-combustible/main/data_ypfb/despachos/202650.csv
    sha256: 1007f6e545991846aef5d970726017aa58fb79b9087b1086398f6cf5565ac7b3
    byte_size: 1081798
    media_type: text/csv
    format: csv
    title: Última partición semanal de despachos efectivos YPFB (CSV)
  - ref: https://raw.githubusercontent.com/sociedatos/bo-combustible/main/data_ypfb/programacion/202650.csv
    sha256: 89bb83d4d8cb60794230583a868f33c09cf397dec8f3bd6e89966117ae26f256
    byte_size: 865164
    media_type: text/csv
    format: csv
    title: Última partición semanal de programación y nominaciones YPFB (CSV)
  - ref: https://raw.githubusercontent.com/sociedatos/bo-combustible/main/data_ypfb/resumen/202650.csv
    sha256: 80c981a0d576a70a5c45a3ca0e17733e509f92b43aeeae09297ba7fed2a6dcb3
    byte_size: 19119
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
