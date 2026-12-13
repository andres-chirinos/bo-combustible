---
type: Attested Computation
title: "Balance de Cumplimiento Distrital YPFB"
description: "Consulta DuckDB reproducible que calcula el volumen programado, volumen despachado y tasa de cumplimiento (litros_despachados / litros_programados) por distrito comercial de YPFB y combustible."
tags:
  - ypfb
  - cumplimiento
  - distritos
  - duckdb
  - "TLP:CLEAR"
status: stable
runtime: duckdb
generated:
  by: "bo-combustible-etl/0.3"
  at: "2026-12-13T04:30:00Z"
sources:
  - id: ds-ypfb
    resource: /datasets/ypfb_despachos_programacion.md
    title: "Despachos, Programación y Resumen Distrital (YPFB)"
  - id: cls-distritos
    resource: /classifications/distritos_ypfb.md
    title: "Clasificación de Distritos Comerciales de YPFB"
---

# Computation

```sql
WITH latest_resumen AS (
    SELECT
        r.fecha_datos,
        r.distrito_codigo,
        COALESCE(d.distrito_nombre, r.distrito_nombre) AS distrito_nombre,
        r.producto_general,
        r.litros_programados,
        r.litros_despachados,
        r.litros_pendientes_confirmacion
    FROM read_csv_auto('data_ypfb/resumen/*.csv', header = true) AS r
    LEFT JOIN read_csv_auto('knowledge/classifications/distritos_ypfb.csv', header = true) AS d
        ON r.distrito_codigo = d.distrito_codigo
)
SELECT
    distrito_codigo,
    distrito_nombre,
    producto_general,
    COUNT(DISTINCT fecha_datos) AS dias_reportados,
    ROUND(SUM(litros_programados), 2) AS total_litros_programados,
    ROUND(SUM(litros_despachados), 2) AS total_litros_despachados,
    ROUND(SUM(litros_pendientes_confirmacion), 2) AS total_litros_pendientes,
    ROUND(
        CASE
            WHEN SUM(litros_programados) > 0
            THEN SUM(litros_despachados) / SUM(litros_programados)
            ELSE NULL
        END,
        4
    ) AS tasa_cumplimiento
FROM latest_resumen
GROUP BY distrito_codigo, distrito_nombre, producto_general
ORDER BY producto_general, tasa_cumplimiento ASC, distrito_codigo;
```

Calcula la ejecución mayorista agregada por distrito comercial y familia de combustible (`Diesel` y `Gasolina`) sobre las particiones semanales de `ypfb_resumen` ([Despachos, Programación y Resumen Distrital (YPFB)](../datasets/ypfb_despachos_programacion.md))[^ds-ypfb] armonizadas contra [Distritos Comerciales de YPFB](../classifications/distritos_ypfb.md).[^cls-distritos]

[^ds-ypfb]: Series semanales `data_ypfb/resumen/*.csv` descritas en `datasets/ypfb_despachos_programacion.md`.
[^cls-distritos]: Vocabulario controlado `classifications/distritos_ypfb.csv`.
