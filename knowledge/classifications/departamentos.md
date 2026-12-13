---
type: Classification
title: "Departamentos de Bolivia (ANH / INE DPA)"
description: "Clasificación territorial controlada de los nueve departamentos de Bolivia usando los códigos numéricos 1 a 9 de la ANH alineados al catálogo DPA del INE (01 a 09)."
resource: /classifications/departamentos.csv
tags:
  - bolivia
  - dpa
  - territorio
  - anh
  - "TLP:CLEAR"
status: stable
generated:
  by: "bo-combustible-etl/0.3"
  at: "2026-12-13T04:30:00Z"
sources:
  - id: contrato-cls-dp
    resource: /classifications/datapackage.yaml
    title: "Data Package Frictionless v2.0 de clasificaciones controladas"
  - id: anh-departamentos
    resource: "https://abastecimiento.prod.anh.gob.bo/api/departamentos"
    title: "Catálogo de departamentos del Portal de Abastecimiento ANH"
x-odkn:
  labels:
    pref_label:
      es: "Departamentos de Bolivia (ANH / INE DPA)"
      en: "Departments of Bolivia (ANH / INE DPA)"
    alt_label:
      es:
        - "Códigos departamentales ANH"
      en:
        - "Bolivia Departmental Codes"
  metadata:
    - path: /classifications/datapackage.yaml
      sha256: "661bf10ea266bd9e329065cc49f919bdec1648b8c20a7e44ff37a1946eade2ce"
      standard: datapackage/2.0
      format: yaml
      license: CC-BY-4.0
  contracts:
    - path: /classifications/classification.schema.json
      sha256: "df2cd61f22d16e521b74a9bb8bac9ccfa020e280119661071d47c0a532d6f93c"
      standard: tableschema/2.0
      format: json
      title: "Table Schema v2.0 de clasificaciones controladas"
  distributions:
    - path: /classifications/departamentos.csv
      sha256: "4c36c633266048a7c02472a1e3aff6f333c95757cae939fa72504dda93d3c889"
      media_type: text/csv
      format: csv
      byte_size: 562
  relations:
    - predicate: dct:spatial
      ref: wd:Q750
---

# Departamentos de Bolivia (ANH / INE DPA)

Lista controlada de los nueve departamentos de Bolivia (`1` Chuquisaca a `9` Pando) publicada por la ANH[^anh-departamentos] y documentada en el paquete [datapackage.yaml](datapackage.yaml).[^contrato-cls-dp] Los códigos enteros `1`..`9` corresponden directamente a los códigos DPA de dos dígitos del INE (`01`..`09`) y rigen la variable [Código Departamental](../variables/departamento_id.md) en [Saldos y Catálogo de Estaciones (ANH)](../datasets/anh_abastecimiento.md).

[^contrato-cls-dp]: Paquete Frictionless v2.0 `classifications/datapackage.yaml`.
[^anh-departamentos]: Endpoint público de departamentos del portal de abastecimiento ANH.
