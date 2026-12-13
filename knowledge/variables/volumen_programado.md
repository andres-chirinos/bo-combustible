---
type: Variable
title: "Volumen Programado (volumen_programado)"
description: "Cuota de combustible líquido nominada y programada por YPFB para entrega a una estación de servicio o cliente en una fecha operativa, expresada en litros."
resource: /datasets/datapackage.yaml#ypfb_programacion/volumen_programado
tags:
  - ypfb
  - programacion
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
      es: "Volumen Programado (volumen_programado)"
      en: "Scheduled Fuel Volume in Liters (volumen_programado)"
  relations:
    - predicate: skos:related
      path: /datasets/ypfb_despachos_programacion.md
    - predicate: skos:related
      path: /variables/cantidad_despachada.md
    - predicate: skos:related
      path: /concepts/despacho_mayorista_ypfb.md
---

# Volumen Programado (`volumen_programado`)

Cuantifica en litros la nominación asignada a cada estación de servicio o cliente en `ypfb_programacion`, acompañada por el indicador booleano de cumplimiento `atendida` y el canal comercial (`VENTAS` o `TRANSFERENCIAS`).[^contrato-dp] Su consolidado distrital corresponde a `litros_programados` en `ypfb_resumen` dentro de [Despachos, Programación y Resumen Distrital (YPFB)](../datasets/ypfb_despachos_programacion.md)[^ds-ypfb] y sirve como denominador en [Balance de Cumplimiento Distrital YPFB](../computations/balance_distrital_ypfb.md).

[^contrato-dp]: Contrato estructural `datasets/datapackage.yaml#ypfb_programacion/volumen_programado`.
[^ds-ypfb]: Dataset mayorista `datasets/ypfb_despachos_programacion.md`.
