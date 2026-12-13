---
okf_version: "0.3"
title: "Monitoreo y Abastecimiento de Combustible en Bolivia (ANH / YPFB)"
description: "Base de conocimiento y datos abiertos sobre inventarios minoristas en estaciones de servicio (ANH) y despachos mayoristas de cisternas (YPFB) en Bolivia bajo el estándar ODKN v0.3/v0.4."
license: "CC-BY-4.0"
x-odkn:
  did: "did:web:datos.bo:bo-combustible"
  base_uri: "https://datos.bo/bundles/bo-combustible/"
  tlp_ceiling: "TLP:CLEAR"
  trust_policy: "gradual"
  prefixes:
    comb: "https://datos.bo/bundles/bo-combustible/"
    dct: "http://purl.org/dc/terms/"
    dcat: "http://www.w3.org/ns/dcat#"
    skos: "http://www.w3.org/2004/02/skos/core#"
    prov: "http://www.w3.org/ns/prov#"
    wd: "https://www.wikidata.org/wiki/"
    schema: "https://schema.org/"
  type_map:
    Classification: data
    Crosswalk: data
    Variable: generic
    Rule: generic
---

# Monitoreo y Abastecimiento de Combustible en Bolivia (ANH / YPFB)

Paquete de conocimiento y datos abiertos estructurado según **OKF v0.3** y **ODKN v0.3/v0.4** que integra la oferta mayorista y programación diaria de **Yacimientos Petrolíferos Fiscales Bolivianos (YPFB)** con los saldos minoristas, disponibilidad en surtidores y directorio georreferenciado de estaciones de servicio de la **Agencia Nacional de Hidrocarburos (ANH)** en los nueve departamentos de Bolivia.

## Contenidos del Bundle

* [Datasets](datasets/index.md) - Series semanales de abastecimiento ANH, catálogo de estaciones, estados discretos ANH v2, archivo histórico v1 congelado y despachos/programación/resumen de YPFB.
* [Clasificaciones](classifications/index.md) - Vocabularios controlados de departamentos (INE DPA), productos ANH, estados cualitativos de saldo y 22 distritos comerciales YPFB.
* [Variables](variables/index.md) - Definiciones semánticas Contract-First vinculadas directamente a `datasets/datapackage.yaml`.
* [Conceptos](concepts/index.md) - Glosario del dominio sobre la cadena de suministro de combustibles, estaciones de servicio y despacho mayorista YPFB.
* [Reglas Analíticas](rules/index.md) - Reglas metodológicas sobre particionado semanal `%Y%W`, huso horario UTC-4, deduplicación, identificadores e independencia de flujos.
* [Cómputos Sancionados](computations/index.md) - Consultas DuckDB reproducibles para contar estaciones por departamento y evaluar cumplimiento distrital YPFB.

## Registro de Curación

* [Bitácora del Bundle](log.md) - Registro cronológico de creación, transiciones de APIs y migración al formato ODKN v0.3/v0.4.
