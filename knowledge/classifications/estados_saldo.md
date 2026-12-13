---
type: Classification
title: "Estados Cualitativos de Saldo ANH"
description: "Clasificación controlada de los tres niveles cualitativos de disponibilidad de combustible en estaciones de servicio reportados por la ANH (bajo, medio, alto)."
resource: /classifications/estados_saldo.csv
tags:
  - disponibilidad
  - saldos
  - anh
  - bolivia
  - "TLP:CLEAR"
status: stable
generated:
  by: "bo-combustible-etl/0.3"
  at: "2026-12-13T04:30:00Z"
sources:
  - id: contrato-cls-dp
    resource: /classifications/datapackage.yaml
    title: "Data Package Frictionless v2.0 de clasificaciones controladas"
  - id: anh-abastecimiento
    resource: "https://abastecimiento.prod.anh.gob.bo"
    title: "Portal de Abastecimiento de Combustibles ANH"
x-odkn:
  labels:
    pref_label:
      es: "Estados Cualitativos de Saldo ANH"
      en: "ANH Qualitative Fuel Stock States"
  metadata:
    - path: /classifications/datapackage.yaml
      sha256: "661bf10ea266bd9e329065cc49f919bdec1648b8c20a7e44ff37a1946eade2ce"
      standard: datapackage/2.0
      format: yaml
      license: CC-BY-4.0
  contracts:
    - path: /classifications/classification.schema.json
      sha256: "df2cd61f22d16e521b74a9bb8bac9ccfa020e280119661071d47c0a532d6f93c"
      standard: tableschema/2.0
      format: json
      title: "Table Schema v2.0 de clasificaciones controladas"
  distributions:
    - path: /classifications/estados_saldo.csv
      sha256: "0004af196bcb32fc8bdaeb121182f4e2af847237114f09985766af453c39defd"
      media_type: text/csv
      format: csv
      byte_size: 331
  relations:
    - predicate: dct:spatial
      ref: wd:Q750
---

# Estados Cualitativos de Saldo ANH

Escala ordinal de tres categorías (`bajo`, `medio`, `alto`) adoptada por la ANH desde agosto de 2026 en su API móvil v2 y portal de abastecimiento[^anh-abastecimiento] y formalizada en [datapackage.yaml](datapackage.yaml).[^contrato-cls-dp] Rige la variable [Estado Cualitativo de Saldo](../variables/saldo_estado.md) tanto en [Saldos Cualitativos Discretos (ANH)](../datasets/anh_saldos_discretos.md) como en [Saldos y Catálogo de Estaciones (ANH)](../datasets/anh_abastecimiento.md).

[^contrato-cls-dp]: Paquete Frictionless v2.0 `classifications/datapackage.yaml`.
[^anh-abastecimiento]: Portal público de Abastecimiento de la ANH.
