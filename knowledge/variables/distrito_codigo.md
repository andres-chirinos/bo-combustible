---
type: Variable
title: "Código de Distrito Comercial YPFB (distrito_codigo)"
description: "Sigla alfabética de tres letras que identifica cada uno de los 22 distritos o zonas comerciales operativos en los datos logísticos de YPFB."
resource: /datasets/datapackage.yaml#ypfb_despachos/distrito_codigo
tags:
  - ypfb
  - distritos
  - logistica
  - territorio
  - "TLP:CLEAR"
status: stable
generated:
  by: "bo-combustible-etl/0.3"
  at: "2026-12-13T04:30:00Z"
sources:
  - id: contrato-dp
    resource: /datasets/datapackage.yaml
    title: "Data Package Frictionless v2.0 de bo-combustible"
  - id: cls-distritos
    resource: /classifications/distritos_ypfb.md
    title: "Clasificación de Distritos Comerciales de YPFB"
x-odkn:
  labels:
    pref_label:
      es: "Código de Distrito Comercial YPFB (distrito_codigo)"
      en: "YPFB Commercial District Code (distrito_codigo)"
  relations:
    - predicate: dct:conformsTo
      path: /classifications/distritos_ypfb.md
    - predicate: dct:spatial
      ref: wd:Q750
    - predicate: skos:related
      path: /datasets/ypfb_despachos_programacion.md
---

# Código de Distrito Comercial YPFB (`distrito_codigo`)

Identifica mediante siglas de tres caracteres (como `SCZ`, `LPZ`, `CEN`, `AMZ` o `YAC`) el distrito o zona comercial responsable del despacho, la programación o el resumen distrital en las tres tablas de [Despachos, Programación y Resumen Distrital (YPFB)](../datasets/ypfb_despachos_programacion.md).[^contrato-dp] Su dominio controlado de 22 distritos se mantiene en [Distritos Comerciales de YPFB](../classifications/distritos_ypfb.md).[^cls-distritos]

[^contrato-dp]: Contrato estructural `datasets/datapackage.yaml#ypfb_despachos/distrito_codigo`.
[^cls-distritos]: Clasificación controlada `classifications/distritos_ypfb.csv`.
