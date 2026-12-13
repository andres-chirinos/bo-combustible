---
type: Attested Computation
title: "Distribución de Estaciones de Servicio por Departamento"
description: "Consulta DuckDB reproducible que contabiliza las estaciones de servicio georreferenciadas en stations.csv agrupadas por departamento mediante la clasificación controlada departamentos.csv."
tags:
  - estaciones
  - departamentos
  - duckdb
  - anh
  - "TLP:CLEAR"
status: stable
runtime: duckdb
generated:
  by: "bo-combustible-etl/0.3"
  at: "2026-12-13T04:30:00Z"
sources:
  - id: ds-abastecimiento
    resource: /datasets/anh_abastecimiento.md
    title: "Saldos y Catálogo de Estaciones (Portal Abastecimiento ANH)"
  - id: cls-departamentos
    resource: /classifications/departamentos.md
    title: "Clasificación de Departamentos de Bolivia (ANH / INE DPA)"
---

# Computation

```sql
SELECT
    d.code AS id_departamento,
    d.label AS departamento,
    COUNT(DISTINCT s.id_eess_saldo) AS n_estaciones
FROM read_csv_auto('stations.csv', header = true) AS s
LEFT JOIN read_csv_auto('knowledge/classifications/departamentos.csv', header = true) AS d
    ON CAST(s.id_departamento AS VARCHAR) = CAST(d.code AS VARCHAR)
GROUP BY d.code, d.label
ORDER BY n_estaciones DESC, CAST(d.code AS INTEGER);
```

Esta consulta reemplaza al bloque heredado `ojs` de la versión OKF v0.2 y produce el conteo exacto de estaciones activas por departamento cruzando `stations.csv` ([Saldos y Catálogo de Estaciones](../datasets/anh_abastecimiento.md))[^ds-abastecimiento] con [Departamentos de Bolivia (ANH / INE DPA)](../classifications/departamentos.md).[^cls-departamentos]

[^ds-abastecimiento]: Catálogo maestro `stations.csv` descrito en `datasets/anh_abastecimiento.md`.
[^cls-departamentos]: Vocabulario controlado `classifications/departamentos.csv`.
