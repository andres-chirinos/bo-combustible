---
type: Variable
title: "Código de Producto ANH (id_producto_abs)"
description: "Código entero controlado del tipo de combustible líquido (0 a 3) utilizado en el portal de Abastecimiento y la API móvil v2 de la ANH."
resource: /datasets/datapackage.yaml#saldos_abastecimiento/id_producto_abs
tags:
  - combustibles
  - productos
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
  - id: cls-productos
    resource: /classifications/productos_anh.md
    title: "Clasificación de Productos de Combustible ANH"
x-odkn:
  labels:
    pref_label:
      es: "Código de Producto ANH (id_producto_abs)"
      en: "ANH Fuel Product Code (id_producto_abs)"
  relations:
    - predicate: dct:conformsTo
      path: /classifications/productos_anh.md
    - predicate: skos:related
      path: /datasets/anh_abastecimiento.md
    - predicate: skos:related
      path: /datasets/anh_saldos_discretos.md
---

# Código de Producto ANH (`id_producto_abs`)

Identifica el combustible líquido reportado en cada registro de `saldos_abastecimiento` y `saldos_discretos`[^contrato-dp] conforme al vocabulario controlado [Productos de Combustible ANH](../classifications/productos_anh.md) (`0` Gasolina Especial, `1` Diésel Oil, `2` Gasolina Premium, `3` Diésel ULS).[^cls-productos] Junto con `id_eess`, compone la llave de deduplicación por snapshot en el extractor de `saldos_abastecimiento`.

[^contrato-dp]: Contrato estructural `datasets/datapackage.yaml#saldos_abastecimiento/id_producto_abs`.
[^cls-productos]: Clasificación controlada `classifications/productos_anh.csv`.
