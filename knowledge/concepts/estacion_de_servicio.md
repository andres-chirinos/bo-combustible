---
type: Concept
title: "Estación de Servicio (EESS)"
description: "Establecimiento regulado de comercialización minorista de combustibles líquidos en Bolivia identificado por id_eess en los sistemas de la ANH."
tags:
  - estaciones
  - surtidor
  - anh
  - bolivia
  - "TLP:CLEAR"
status: stable
generated:
  by: "bo-combustible-etl/0.3"
  at: "2026-12-13T04:30:00Z"
sources:
  - id: ds-abastecimiento
    resource: /datasets/anh_abastecimiento.md
    title: "Saldos y Catálogo de Estaciones (Portal Abastecimiento ANH)"
x-odkn:
  labels:
    pref_label:
      es: "Estación de Servicio (EESS)"
      en: "Fuel Retail Station (EESS)"
    alt_label:
      es:
        - "Surtidor"
        - "EESS"
  relations:
    - predicate: skos:broader
      path: /concepts/cadena_suministro_combustibles.md
    - predicate: skos:related
      path: /variables/id_eess.md
    - predicate: skos:related
      path: /rules/deduplicacion_y_identificadores.md
---

# Estación de Servicio (EESS)

Punto de expendio minorista autorizado por la Agencia Nacional de Hidrocarburos (ANH) para la venta al público de combustibles líquidos (Gasolina Especial, Diésel Oil, Gasolina Premium y Diésel ULS). En el catálogo maestro `estaciones` (`stations.csv`, documentado en [Saldos y Catálogo de Estaciones (ANH)](../datasets/anh_abastecimiento.md)),[^ds-abastecimiento] cada estación cuenta con identificador numérico único (`id_eess_saldo`, equivalente a [Identificador de Estación (`id_eess`)](../variables/id_eess.md)), nombre comercial, dirección, código departamental (`id_departamento`) y coordenadas WGS84 (`latitud`, `longitud`).

En los registros de YPFB las estaciones se referencian únicamente por razón social textual (`cliente` / `estacion`), sin un identificador numérico compartido con la ANH (ver [Deduplicación e Identificadores](../rules/deduplicacion_y_identificadores.md)).

[^ds-abastecimiento]: Catálogo `estaciones` y serie `saldos_abastecimiento` en `datasets/anh_abastecimiento.md`.
