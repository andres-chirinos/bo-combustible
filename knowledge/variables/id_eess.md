---
type: Variable
title: "Identificador de Estación de Servicio (id_eess)"
description: "Identificador entero único asignado por la ANH a cada estación de servicio para vincular sus capturas de saldo con el directorio georreferenciado."
resource: /datasets/datapackage.yaml#saldos_abastecimiento/id_eess
tags:
  - identificador
  - estaciones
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
  - id: regla-ids
    resource: /rules/deduplicacion_y_identificadores.md
    title: "Regla de Deduplicación e Identificadores entre Fuentes"
x-odkn:
  labels:
    pref_label:
      es: "Identificador de Estación de Servicio (id_eess)"
      en: "Fuel Station Identifier (id_eess)"
  relations:
    - predicate: skos:related
      path: /concepts/estacion_de_servicio.md
    - predicate: skos:related
      path: /datasets/anh_abastecimiento.md
    - predicate: skos:related
      path: /datasets/anh_saldos_discretos.md
    - predicate: skos:related
      path: /datasets/anh_saldos_historicos.md
---

# Identificador de Estación de Servicio (`id_eess`)

Clave numérica principal de estación utilizada de forma homogénea en `saldos_abastecimiento`, `saldos_discretos` y `saldos_historicos`.[^contrato-dp] En el directorio maestro `estaciones` (`stations.csv`), esta misma clave recibe el nombre `id_eess_saldo` y permite unir cualquier captura de saldo con coordenadas y nombre comercial (ver [Deduplicación e Identificadores](../rules/deduplicacion_y_identificadores.md)[^regla-ids] y [Estación de Servicio](../concepts/estacion_de_servicio.md)).

[^contrato-dp]: Contrato estructural `datasets/datapackage.yaml#saldos_abastecimiento/id_eess`.
[^regla-ids]: Regla metodológica `rules/deduplicacion_y_identificadores.md`.
