---
type: Variable
title: "Estado Cualitativo de Saldo (saldo_estado)"
description: "Categoría cualitativa ordinal de disponibilidad de combustible en estación de servicio (bajo, medio, alto) publicada por la ANH."
resource: /datasets/datapackage.yaml#saldos_discretos/saldo_estado
tags:
  - disponibilidad
  - saldos
  - anh
  - "TLP:CLEAR"
status: stable
generated:
  by: "bo-combustible-etl/0.3"
  at: "2026-12-13T04:30:00Z"
sources:
  - id: contrato-dp
    resource: /datasets/datapackage.yaml
    title: "Data Package Frictionless v2.0 de bo-combustible"
  - id: cls-estados
    resource: /classifications/estados_saldo.md
    title: "Clasificación de Estados Cualitativos de Saldo ANH"
x-odkn:
  labels:
    pref_label:
      es: "Estado Cualitativo de Saldo (saldo_estado)"
      en: "Qualitative Fuel Stock State (saldo_estado)"
  relations:
    - predicate: dct:conformsTo
      path: /classifications/estados_saldo.md
    - predicate: skos:related
      path: /datasets/anh_saldos_discretos.md
    - predicate: skos:related
      path: /datasets/anh_abastecimiento.md
---

# Estado Cualitativo de Saldo (`saldo_estado`)

Representa el nivel discreto de disponibilidad (`bajo`, `medio`, `alto`) asignado por la ANH a cada estación y producto en [Saldos Cualitativos Discretos (ANH)](../datasets/anh_saldos_discretos.md)[^contrato-dp] y replicado en [Saldos y Catálogo de Estaciones (ANH)](../datasets/anh_abastecimiento.md). Sus valores permitidos se gobiernan mediante [Estados Cualitativos de Saldo ANH](../classifications/estados_saldo.md).[^cls-estados]

[^contrato-dp]: Contrato estructural `datasets/datapackage.yaml#saldos_discretos/saldo_estado`.
[^cls-estados]: Clasificación controlada `classifications/estados_saldo.csv`.
