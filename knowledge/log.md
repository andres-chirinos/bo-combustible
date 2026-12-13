# Bitácora de Curación — Monitoreo y Abastecimiento de Combustible en Bolivia

## 2026-12-13

- Migración integral de `knowledge/` desde OKF v0.2 hacia **OKF v0.3 / ODKN v0.3-v0.4** (`did:web:datos.bo:bo-combustible`).
- Adopción de arquitectura **Contract-First DRY**: reemplazo del antiguo `knowledge/datapackage.yaml` por `knowledge/datasets/datapackage.yaml` y siete contratos Table Schema v2.0 (`*.schema.json`), incorporando `fecha_ultima_venta` en `saldos_historicos` y documentando `id_entidad` nullable en `estaciones`.
- Creación de 4 conceptos `Dataset`, 4 clasificaciones controladas (`departamentos`, `productos_anh`, `estados_saldo`, `distritos_ypfb` con los 22 distritos observados), 8 variables semánticas vinculadas por contrato, 3 conceptos del dominio, 3 reglas analíticas y 2 cómputos DuckDB reproducibles (reemplazando el fragmento heredado `ojs`).
- Incorporación de sidecars ODKN `.odkn/access/` (descriptores tabulares `duckdb-tabular`) y `.odkn/policy/` (`TLP:CLEAR`, `L0`), así como sincronización determinística de hashes y ejecución independiente por fuente de actualización.

## 2026-10-01

- Integración del portal público de Abastecimiento de la ANH (`abastecimiento.prod.anh.gob.bo`) generando `data_abastecimiento/{YYYYWW}.csv` y actualizando el directorio georreferenciado `stations.csv`.
- Integración del sistema de consulta mayorista de YPFB (`consulta.ypfb.gob.bo`) generando las tablas semanales `data_ypfb/despachos/`, `data_ypfb/programacion/` y `data_ypfb/resumen/`.
- Publicación inicial del catálogo de documentación en `knowledge/index.md` y `knowledge/datapackage.yaml` (formato OKF v0.2).

## 2026-08-20

- Transición de la API móvil de la ANH desde volúmenes continuos en litros (`data/`, congelada tras la semana `202631`) hacia estados cualitativos discretos (`bajo`, `medio`, `alto`) almacenados en `data_discrete/` desde la semana `202633`.

## 2025-03-18

- Creación inicial del repositorio `bo-combustible` y despliegue de la recolección periódica automatizada mediante GitHub Actions sobre la API móvil v1 de la ANH (`data/202511.csv` y catálogo base `stations.csv`).
