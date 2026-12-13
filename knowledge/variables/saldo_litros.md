---
type: Variable
title: "Saldo Disponible en Litros (saldo_litros)"
description: "Volumen continuo de combustible disponible en los tanques de una estación de servicio, expresado en litros según el portal de Abastecimiento de la ANH."
resource: /datasets/datapackage.yaml#saldos_abastecimiento/saldo_litros
tags:
  - volumen
  - inventario
  - anh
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
  - id: ds-abastecimiento
    resource: /datasets/anh_abastecimiento.md
    title: "Saldos y Catálogo de Estaciones (Portal Abastecimiento ANH)"
x-odkn:
  labels:
    pref_label:
      es: "Saldo Disponible en Litros (saldo_litros)"
      en: "Available Fuel Stock in Liters (saldo_litros)"
  relations:
    - predicate: skos:related
      path: /datasets/anh_abastecimiento.md
    - predicate: skos:related
      path: /variables/saldo_estado.md
---

# Saldo Disponible en Litros (`saldo_litros`)

Mide el inventario físico reportado en litros en tanques de la estación de servicio para un producto determinado en cada snapshot del portal de Abastecimiento de la ANH.[^contrato-dp] Complementa la escala cualitativa [Estado Cualitativo de Saldo (`saldo_estado`)](saldo_estado.md) dentro de [Saldos y Catálogo de Estaciones (ANH)](../datasets/anh_abastecimiento.md)[^ds-abastecimiento], permitiendo estimar tasas de agotamiento y reposición tras la llegada de cisternas de YPFB.

[^contrato-dp]: Contrato estructural `datasets/datapackage.yaml#saldos_abastecimiento/saldo_litros`.
[^ds-abastecimiento]: Dataset operativo `datasets/anh_abastecimiento.md`.
