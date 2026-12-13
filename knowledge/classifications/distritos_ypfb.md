---
type: Classification
title: "Distritos Comerciales de YPFB"
description: "Clasificación controlada de los 22 distritos y zonas comerciales operativos de YPFB extraídos de las series de despachos, programación y resumen distrital."
resource: /classifications/distritos_ypfb.csv
tags:
  - ypfb
  - distritos
  - logistica
  - bolivia
  - "TLP:CLEAR"
status: stable
generated:
  by: "bo-combustible-etl/0.3"
  at: "2026-12-13T04:30:00Z"
sources:
  - id: contrato-cls-dp
    resource: /classifications/datapackage.yaml
    title: "Data Package Frictionless v2.0 de clasificaciones controladas"
  - id: ypfb-consulta
    resource: "https://consulta.ypfb.gob.bo/"
    title: "Portal de Consulta Pública de Despachos y Programación YPFB"
x-odkn:
  labels:
    pref_label:
      es: "Distritos Comerciales de YPFB"
      en: "YPFB Commercial Districts"
  metadata:
    - path: /classifications/datapackage.yaml
      sha256: "661bf10ea266bd9e329065cc49f919bdec1648b8c20a7e44ff37a1946eade2ce"
      standard: datapackage/2.0
      format: yaml
      license: CC-BY-4.0
  contracts:
    - path: /classifications/distritos_ypfb.schema.json
      sha256: "3a849b3ba8e77d5f730549925f4562049026e3639e263290582a3a3fd1c88362"
      standard: tableschema/2.0
      format: json
      title: "Table Schema v2.0 de distritos comerciales YPFB"
  distributions:
    - path: /classifications/distritos_ypfb.csv
      sha256: "7a394df6b5ef040aa9c6de7c6d143694d28399ea0c2145d23a151757c744f46c"
      media_type: text/csv
      format: csv
      byte_size: 1824
  relations:
    - predicate: dct:spatial
      ref: wd:Q750
---

# Distritos Comerciales de YPFB

Catálogo de los 22 distritos y zonas comerciales operativos publicados en el portal público de YPFB[^ypfb-consulta] y empaquetados en [datapackage.yaml](datapackage.yaml).[^contrato-cls-dp] A diferencia de la división político-administrativa de nueve departamentos de la ANH ([Departamentos de Bolivia](departamentos.md)), la logística mayorista de YPFB subdivide varios departamentos en múltiples zonas comerciales (por ejemplo `SCZ`, `PSZ`, `CAM` y `SJC` en Santa Cruz; `TAR`, `YAC`, `BER` y `VLM` en Tarija; `AMZ`, `GUA` y `TRI` en el norte amazónico y Beni). Rige la variable [Código de Distrito Comercial YPFB](../variables/distrito_codigo.md) en [Despachos, Programación y Resumen Distrital (YPFB)](../datasets/ypfb_despachos_programacion.md).

[^contrato-cls-dp]: Paquete Frictionless v2.0 `classifications/datapackage.yaml`.
[^ypfb-consulta]: Portal público de consulta logística de YPFB.
