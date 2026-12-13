---
type: Dataset
title: "Saldos Históricos Continuos (API Móvil v1 ANH, Congelado)"
description: "Archivo histórico congelado (marzo 2025 a agosto 2026) con volúmenes continuos en litros de telemedición Octano, B-SISA/BSA y planta extraídos de la API móvil v1 de la ANH."
resource: "https://github.com/sociedatos/bo-combustible"
tags:
  - combustibles
  - anh
  - historico
  - telemedicion
  - bolivia
  - "TLP:CLEAR"
status: stable
generated:
  by: "bo-combustible-etl/0.3"
  at: "2026-12-13T04:30:00Z"
sources:
  - id: anh-mobile-v1
    resource: "https://www.anh.gob.bo"
    title: "Agencia Nacional de Hidrocarburos (ANH) — Archivo de API Móvil v1"
  - id: contrato-dp
    resource: /datasets/datapackage.yaml
    title: "Data Package Frictionless v2.0 de bo-combustible"
x-odkn:
  labels:
    pref_label:
      es: "Saldos Históricos Continuos (API Móvil v1 ANH)"
      en: "Historical Continuous Fuel Balances (ANH Mobile API v1, Frozen)"
    alt_label:
      es:
        - "Archivo histórico ANH 2025-2026"
      en:
        - "ANH v1 Frozen Volumetric Archive"
  coverage:
    temporal:
      start: "2025-03-18"
      end: "2026-08-09"
      accrual_periodicity: P1W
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
    - path: /datasets/saldos_historicos.schema.json
      sha256: "f68519826a507a10c9d4653b133c40adfa9065e5e57f1fd0f3d718b8ae0bc410"
      standard: tableschema/2.0
      format: json
      title: "Table Schema v2.0 de saldos_historicos (7 columnas, fecha_ultima_venta opcional)"
  distributions:
    - ref: "https://raw.githubusercontent.com/sociedatos/bo-combustible/main/data/202631.csv"
      sha256: "d1eb1e3807afcdc299aa2e1a7cbcec98a8495e05044be660dcac16c51a8d8185"
      byte_size: 3097074
      media_type: text/csv
      format: csv
      title: "Última partición semanal congelada de la serie histórica ANH v1 (CSV)"
  lineage:
    - relation: prov:wasDerivedFrom
      ref: "https://www.anh.gob.bo"
      repository: "https://github.com/sociedatos/bo-combustible"
      engine: python-pandas
      job: anh-mobile-v1-archive
  relations:
    - predicate: dct:spatial
      ref: wd:Q750
    - predicate: skos:related
      path: /datasets/anh_saldos_discretos.md
    - predicate: skos:related
      path: /rules/particionado_semanal_y_fechas.md
---

# Saldos Históricos Continuos (API Móvil v1 ANH, Congelado)

Archivo histórico cerrado que abarca 74 particiones semanales (`data/202511.csv` a `data/202631.csv`, más de 12 millones de registros) recolectadas desde la API móvil v1 de la ANH hasta su reemplazo en agosto de 2026.[^anh-mobile-v1] Su contrato estructural vive en [datapackage.yaml](datapackage.yaml)[^contrato-dp] y [saldos_historicos.schema.json](saldos_historicos.schema.json).

## Consideraciones Metodológicas

- **Serie congelada:** No recibe nuevas actualizaciones; el monitoreo continuo en litros fue retomado en octubre de 2026 por [Saldos y Catálogo de Estaciones (ANH)](anh_abastecimiento.md) y en estados discretos desde agosto de 2026 por [Saldos Cualitativos Discretos (ANH)](anh_saldos_discretos.md).
- **Cambio de esquema en `202625.csv`:** Los primeros 67 archivos (`202511.csv`..`202624.csv`) tienen seis columnas; a partir de `202625.csv` y hasta `202631.csv` (siete archivos) se incorpora la columna opcional `fecha_ultima_venta` (ver [Particionado Semanal y Fechas](../rules/particionado_semanal_y_fechas.md)). Al leer toda la carpeta `data/*.csv` en DuckDB o pandas debe habilitarse `union_by_name=true`.
- **Codificación BSA y calibración:** Esta serie utiliza códigos `id_producto_bsa` (p. ej. `2, 3, 4, 7, 8, 10`) distintos de `id_producto_abs` y presenta valores negativos puntuales en `saldo_octano` y `saldo_planta` por desfases de telemedición.

[^anh-mobile-v1]: Serie histórica capturada desde el servicio móvil v1 de la Agencia Nacional de Hidrocarburos (ANH).
[^contrato-dp]: Descriptor Frictionless Data Package v2.0 `datasets/datapackage.yaml`.
