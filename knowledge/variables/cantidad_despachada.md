---
type: Variable
title: "Cantidad Despachada (cantidad_despachada)"
description: "Volumen efectivo de combustible líquido despachado por camión cisterna desde una planta de almacenaje de YPFB, expresado en litros."
resource: /datasets/datapackage.yaml#ypfb_despachos/cantidad_despachada
tags:
  - ypfb
  - despachos
  - volumen
  - litros
  - "TLP:CLEAR"
status: stable
generated:
  by: "bo-combustible-etl/0.3"
  at: "2026-12-13T04:30:00Z"
sources:
  - id: contrato-dp
    resource: /datasets/datapackage.yaml
    title: "Data Package Frictionless v2.0 de bo-combustible"
  - id: ds-ypfb
    resource: /datasets/ypfb_despachos_programacion.md
    title: "Despachos, Programación y Resumen Distrital (YPFB)"
x-odkn:
  labels:
    pref_label:
      es: "Cantidad Despachada (cantidad_despachada)"
      en: "Dispatched Fuel Volume in Liters (cantidad_despachada)"
  relations:
    - predicate: skos:related
      path: /datasets/ypfb_despachos_programacion.md
    - predicate: skos:related
      path: /variables/volumen_programado.md
    - predicate: skos:related
      path: /concepts/despacho_mayorista_ypfb.md
---

# Cantidad Despachada (`cantidad_despachada`)

Registra el volumen en litros (unidad `L`) efectivamente cargado y despachado en cada cisterna dentro de `ypfb_despachos`.[^contrato-dp] Su suma agregada a nivel distrital alimenta `litros_despachados` en `ypfb_resumen` dentro de [Despachos, Programación y Resumen Distrital (YPFB)](../datasets/ypfb_despachos_programacion.md)[^ds-ypfb] y contrasta con [Volumen Programado (`volumen_programado`)](volumen_programado.md) para medir la ejecución logística diaria.

[^contrato-dp]: Contrato estructural `datasets/datapackage.yaml#ypfb_despachos/cantidad_despachada`.
[^ds-ypfb]: Dataset mayorista `datasets/ypfb_despachos_programacion.md`.
