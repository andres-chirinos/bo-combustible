---
type: Rule
title: "Fuentes Independientes y Disponibilidad Parcial"
description: "Regla operativa sobre el aislamiento de los tres flujos horarios de captura (anh-discrete, anh-abastecimiento, ypfb) y la interpretación de capturas parciales cuando una fuente o porción de consultas falla."
tags:
  - pipelines
  - resiliencia
  - disponibilidad-parcial
  - calidad-datos
  - "TLP:CLEAR"
status: stable
generated:
  by: "bo-combustible-etl/0.3"
  at: "2026-12-13T04:30:00Z"
sources:
  - id: ds-abastecimiento
    resource: /datasets/anh_abastecimiento.md
    title: "Saldos y Catálogo de Estaciones (Portal Abastecimiento ANH)"
  - id: ds-ypfb
    resource: /datasets/ypfb_despachos_programacion.md
    title: "Despachos, Programación y Resumen Distrital (YPFB)"
x-odkn:
  labels:
    pref_label:
      es: "Fuentes Independientes y Disponibilidad Parcial"
      en: "Independent Extraction Flows and Partial Availability Semantics"
  relations:
    - predicate: skos:related
      path: /datasets/anh_abastecimiento.md
    - predicate: skos:related
      path: /datasets/anh_saldos_discretos.md
    - predicate: skos:related
      path: /datasets/ypfb_despachos_programacion.md
    - predicate: skos:related
      path: /rules/particionado_semanal_y_fechas.md
---

# Fuentes Independientes y Disponibilidad Parcial

## 1. Aislamiento de los Tres Flujos Activos

Los datos activos del repositorio provienen de tres servicios externos independientes que escriben en rutas completamente disjuntas:

1. `anh-discrete` (`update/update.py`) → `data_discrete/{YYYYWW}.csv`
2. `anh-abastecimiento` (`update/update_abastecimiento.py --update-stations`) → `data_abastecimiento/{YYYYWW}.csv` y `stations.csv`[^ds-abastecimiento]
3. `ypfb` (`update/update_ypfb.py`) → `data_ypfb/{despachos,programacion,resumen}/{YYYYWW}.csv`[^ds-ypfb]

La orquestación en GitHub Actions ejecuta cada flujo en un trabajo paralelo independiente (`fail-fast: false`) y consolida en la rama `main` únicamente los artefactos de los flujos exitosos. Así, una indisponibilidad HTTP (p. ej. `503` en YPFB) nunca impide persistir las capturas de la ANH ni viceversa.

## 2. Semántica de Disponibilidad Parcial

- **Entre fuentes:** Para una misma hora `T`, puede existir captura en `saldos_abastecimiento` y `saldos_discretos` sin actualización simultánea en `data_ypfb/` (o al revés). Los cruces temporales entre ANH y YPFB deben usar ventanas de tolerancia (por ejemplo, mismo día operativo `fecha_datos` o última captura disponible ≤ 2 horas) en lugar de igualdad exacta de `fecha_actualizacion` y `fecha_captura`.
- **Dentro de los extractores ANH:** Las consultas iteran 36 combinaciones `(departamento 1..9 × producto 0..3)` con tolerancia por porción; si una combinación falla tras reintentos, el resto de combinaciones exitosas se guarda igualmente. Antes de calcular totales nacionales en un timestamp puntual, verifique el conteo de departamentos y productos presentes (`COUNT(DISTINCT departamento_id) = 9`).

[^ds-abastecimiento]: Flujo ANH Abastecimiento documentado en `datasets/anh_abastecimiento.md`.
[^ds-ypfb]: Flujo YPFB documentado en `datasets/ypfb_despachos_programacion.md`.
