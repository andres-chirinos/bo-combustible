---
type: Classification
title: "Productos de Combustible ANH"
description: "Clasificación controlada de los cuatro combustibles líquidos monitoreados por la ANH en su portal de abastecimiento y API móvil v2 (códigos 0 a 3)."
resource: /classifications/productos_anh.csv
tags:
  - combustibles
  - productos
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
      es: "Productos de Combustible ANH"
      en: "ANH Fuel Product Codes"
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
    - path: /classifications/productos_anh.csv
      sha256: "ccd0c1d90c38b6841c10b8999032068360e708c41ac08eee1c67266b17986ee8"
      media_type: text/csv
      format: csv
      byte_size: 552
  relations:
    - predicate: dct:spatial
      ref: wd:Q750
---

# Productos de Combustible ANH

Vocabulario controlado de códigos de producto (`0` Gasolina Especial, `1` Diésel Oil, `2` Gasolina Premium, `3` Diésel ULS) utilizado en el portal de abastecimiento ANH[^anh-abastecimiento] y descrito en [datapackage.yaml](datapackage.yaml).[^contrato-cls-dp] Este catálogo define el dominio de la variable [Código de Producto ANH](../variables/id_producto_abs.md) en [Saldos y Catálogo de Estaciones (ANH)](../datasets/anh_abastecimiento.md) y [Saldos Cualitativos Discretos (ANH)](../datasets/anh_saldos_discretos.md). No debe confundirse con la codificación heredada `id_producto_bsa` de la serie histórica congelada [Saldos Históricos Continuos (ANH v1)](../datasets/anh_saldos_historicos.md).

[^contrato-cls-dp]: Paquete Frictionless v2.0 `classifications/datapackage.yaml`.
[^anh-abastecimiento]: Portal público de Abastecimiento de la ANH.
