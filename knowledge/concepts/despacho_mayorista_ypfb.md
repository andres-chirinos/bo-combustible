---
type: Concept
title: "Despacho Mayorista de Cisternas (YPFB)"
description: "Ciclo operativo mayorista de YPFB que comprende la nominación diaria de volúmenes por estación, la carga y salida confirmada de camiones cisterna y el balance por distrito comercial."
tags:
  - ypfb
  - despachos
  - cisternas
  - logistica
  - bolivia
  - "TLP:CLEAR"
status: stable
generated:
  by: "bo-combustible-etl/0.3"
  at: "2026-12-13T04:30:00Z"
sources:
  - id: ds-ypfb
    resource: /datasets/ypfb_despachos_programacion.md
    title: "Despachos, Programación y Resumen Distrital (YPFB)"
x-odkn:
  labels:
    pref_label:
      es: "Despacho Mayorista de Cisternas (YPFB)"
      en: "YPFB Wholesale Tanker Dispatch"
  relations:
    - predicate: skos:broader
      path: /concepts/cadena_suministro_combustibles.md
    - predicate: skos:related
      path: /variables/cantidad_despachada.md
    - predicate: skos:related
      path: /variables/volumen_programado.md
    - predicate: skos:related
      path: /classifications/distritos_ypfb.md
---

# Despacho Mayorista de Cisternas (YPFB)

Proceso de abastecimiento mayorista administrado por YPFB desde sus plantas de almacenaje hacia estaciones de servicio y clientes directos a través de 22 distritos y zonas comerciales ([Distritos Comerciales de YPFB](../classifications/distritos_ypfb.md)). En [Despachos, Programación y Resumen Distrital (YPFB)](../datasets/ypfb_despachos_programacion.md),[^ds-ypfb] este ciclo se refleja en tres vistas:

- **Programación (`ypfb_programacion`):** Volúmenes nominados ([Volumen Programado](../variables/volumen_programado.md)) por estación y canal (`VENTAS` o `TRANSFERENCIAS`), con indicador booleano de atención (`atendida`).
- **Despachos efectivos (`ypfb_despachos`):** Salidas individuales de cisternas identificadas por `placa_despacho`, [Cantidad Despachada](../variables/cantidad_despachada.md), confirmación SIGOPER/ESTIGIA (`despacho_confirmado`), marca temporal de planta (`fecha_despacho_efectivo_hora`) y disponibilidad de telemetría satelital (`gps`).
- **Resumen distrital (`ypfb_resumen`):** Consolidado operativo por distrito y `producto_general` (`Diesel` o `Gasolina`) que resume `litros_programados`, `litros_despachados` y `litros_pendientes_confirmacion`.

[^ds-ypfb]: Dataset mayorista `datasets/ypfb_despachos_programacion.md`.
