---
type: Variable
title: "Código Departamental (departamento_id)"
description: "Identificador numérico del departamento de Bolivia (1 a 9) utilizado por la ANH y equivalente al catálogo DPA del INE (01 a 09)."
resource: /datasets/datapackage.yaml#saldos_abastecimiento/departamento_id
tags:
  - territorio
  - dpa
  - bolivia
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
  - id: cls-departamentos
    resource: /classifications/departamentos.md
    title: "Clasificación de Departamentos de Bolivia (ANH / INE DPA)"
x-odkn:
  labels:
    pref_label:
      es: "Código Departamental (departamento_id)"
      en: "Department Identifier (departamento_id)"
  relations:
    - predicate: dct:conformsTo
      path: /classifications/departamentos.md
    - predicate: dct:spatial
      ref: wd:Q750
    - predicate: skos:related
      path: /datasets/anh_abastecimiento.md
---

# Código Departamental (`departamento_id`)

Ubica cada estación de servicio en uno de los nueve departamentos de Bolivia (`1` Chuquisaca a `9` Pando) dentro de `saldos_abastecimiento`,[^contrato-dp] coincidiendo con `id_departamento` en `estaciones` (`stations.csv`). Conforma con [Departamentos de Bolivia (ANH / INE DPA)](../classifications/departamentos.md)[^cls-departamentos] y se utiliza en el cómputo [Distribución de Estaciones por Departamento](../computations/estaciones_por_departamento.md).

[^contrato-dp]: Contrato estructural `datasets/datapackage.yaml#saldos_abastecimiento/departamento_id`.
[^cls-departamentos]: Clasificación controlada `classifications/departamentos.csv`.
