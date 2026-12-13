---
type: Concept
title: "Cadena de Suministro de Combustibles en Bolivia"
description: "Marco operativo y digital que conecta el despacho mayorista de cisternas desde plantas de almacenaje (YPFB) con el inventario minorista en estaciones de servicio reguladas (ANH)."
tags:
  - combustibles
  - cadena-suministro
  - anh
  - ypfb
  - bolivia
  - "TLP:CLEAR"
status: stable
generated:
  by: "bo-combustible-etl/0.3"
  at: "2026-12-13T04:30:00Z"
sources:
  - id: anh-portal
    resource: "https://abastecimiento.prod.anh.gob.bo"
    title: "Portal de Abastecimiento de Combustibles ANH"
  - id: ypfb-consulta
    resource: "https://consulta.ypfb.gob.bo/"
    title: "Portal de Consulta Pública de Despachos y Programación YPFB"
x-odkn:
  labels:
    pref_label:
      es: "Cadena de Suministro de Combustibles en Bolivia"
      en: "Bolivia Liquid Fuel Supply Chain"
  relations:
    - predicate: dct:spatial
      ref: wd:Q750
    - predicate: skos:narrower
      path: /concepts/despacho_mayorista_ypfb.md
    - predicate: skos:narrower
      path: /concepts/estacion_de_servicio.md
---

# Cadena de Suministro de Combustibles en Bolivia

El abastecimiento de hidrocarburos líquidos en Bolivia (Gasolina Especial, Diésel Oil, Gasolina Premium y Diésel ULS) se observa en este bundle a través de dos capas institucionales complementarias:

1. **Nivel mayorista y logística de planta (YPFB):**[^ypfb-consulta] YPFB gestiona las nominaciones diarias por estación (`ypfb_programacion`), la salida física de camiones cisterna con confirmación SIGOPER/ESTIGIA (`ypfb_despachos`) y los balances agregados por distrito comercial (`ypfb_resumen`), descritos en [Despacho Mayorista de Cisternas (YPFB)](despacho_mayorista_ypfb.md) y [Despachos, Programación y Resumen Distrital (YPFB)](../datasets/ypfb_despachos_programacion.md).
2. **Nivel minorista y supervisión en surtidores (ANH):**[^anh-portal] La ANH monitorea en línea el volumen disponible en tanques (`saldo_litros`), el estado cualitativo (`saldo_estado`), la actividad de ventas (`con_venta`, `fecha_ultima_venta`) y el catálogo georreferenciado de surtidores, descritos en [Estación de Servicio (EESS)](estacion_de_servicio.md), [Saldos y Catálogo de Estaciones (ANH)](../datasets/anh_abastecimiento.md) y [Saldos Cualitativos Discretos (ANH)](../datasets/anh_saldos_discretos.md).

El cruce de ambas capas permite detectar cuellos de botella entre programación y despacho efectivo, tiempos de tránsito hacia surtidores y episodios de desabastecimiento local (nominaciones `atendida = false` combinadas con `saldo_estado = 'bajo'`).

[^anh-portal]: Fuente minorista de la Agencia Nacional de Hidrocarburos (ANH).
[^ypfb-consulta]: Fuente mayorista de Yacimientos Petrolíferos Fiscales Bolivianos (YPFB).
