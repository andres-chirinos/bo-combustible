---
type: Rule
title: "Particionado Semanal (%Y%W), Fechas y Brechas"
description: "Regla metodológica sobre el nombrado semanal %Y%W de particiones CSV, el huso horario America/La_Paz (UTC-4), la brecha de la semana 202647 y el cambio de esquema en data/202625.csv..202631.csv."
tags:
  - particionado
  - fechas
  - calidad-datos
  - esquema
  - "TLP:CLEAR"
status: stable
generated:
  by: "bo-combustible-etl/0.3"
  at: "2026-12-13T04:30:00Z"
sources:
  - id: ds-abastecimiento
    resource: /datasets/anh_abastecimiento.md
    title: "Saldos y Catálogo de Estaciones (Portal Abastecimiento ANH)"
  - id: ds-historicos
    resource: /datasets/anh_saldos_historicos.md
    title: "Saldos Históricos Continuos (API Móvil v1 ANH, Congelado)"
x-odkn:
  labels:
    pref_label:
      es: "Particionado Semanal (%Y%W), Fechas y Brechas"
      en: "Weekly %Y%W Sharding, Timezone, and Schema Evolution Rules"
  relations:
    - predicate: skos:related
      path: /datasets/anh_abastecimiento.md
    - predicate: skos:related
      path: /datasets/anh_saldos_discretos.md
    - predicate: skos:related
      path: /datasets/anh_saldos_historicos.md
    - predicate: skos:related
      path: /datasets/ypfb_despachos_programacion.md
---

# Particionado Semanal (`%Y%W`), Fechas y Brechas

## 1. Convención de Particionado y Huso Horario

- Todas las series temporales del repositorio se particionan en archivos semanales nombrados `YYYYWW.csv` usando `strftime('%Y%W')` de Python (semana con inicio en lunes, numeración `00`–`53`), calculado sobre la hora local de Bolivia (`America/La_Paz`, `UTC-4`).
- Las marcas temporales `fecha_actualizacion`, `fecha_actualizacion_sistema`, `fecha_ultima_venta` y `fecha_captura` se almacenan en formato `YYYY-MM-DD HH:MM:SS` en hora local `UTC-4` sin sufijo de zona horaria; en contraste, `fecha_despacho_efectivo_hora` en `ypfb_despachos` incluye el desplazamiento ISO 8601 `-04:00`.
- En YPFB, `fecha_datos` representa la fecha operativa reportada por el portal y puede anteceder en un día a `fecha_captura` cuando la captura ocurre pasada la medianoche.

## 2. Brecha Documentada: Semana `202647`

- Las series activas `data_discrete/`, `data_abastecimiento/` y `data_ypfb/{despachos,programacion,resumen}/` carecen de archivo `202647.csv` (finales de noviembre de 2026).
- Esta ausencia se debió a una falla `503 Service Unavailable` del portal de YPFB en el antiguo flujo acoplado de GitHub Actions que descartó las capturas exitosas de la ANH en esa semana (resuelto mediante [Fuentes Independientes](fuentes_independientes.md)). Cualquier cálculo de promedios móviles o conteos semanales debe tratar `202647` como semana faltante (`NULL`), no como cero.[^ds-abastecimiento]

## 3. Cambio de Esquema en el Archivo Histórico `data/*.csv`

- En [Saldos Históricos Continuos (ANH v1)](../datasets/anh_saldos_historicos.md),[^ds-historicos] los archivos `data/202511.csv` a `data/202624.csv` (67 archivos) contienen **6 columnas**, mientras que `data/202625.csv` a `data/202631.csv` (7 archivos) incorporan la séptima columna `fecha_ultima_venta`.
- Al consolidar múltiples semanas de `data/*.csv`, utilice siempre unión por nombre de columna (`read_csv('data/*.csv', union_by_name=true)` en DuckDB o `pd.concat` en pandas).

[^ds-abastecimiento]: Serie activa semanal documentada en `datasets/anh_abastecimiento.md`.
[^ds-historicos]: Serie congelada `data/*.csv` documentada en `datasets/anh_saldos_historicos.md`.
