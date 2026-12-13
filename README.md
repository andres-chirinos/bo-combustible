# bo-combustible

Monitoreo abierto de saldos, abastecimiento, despachos y programación de combustibles líquidos (Gasolina y Diésel) en estaciones de servicio y distritos comerciales de Bolivia, a partir de fuentes públicas de la **Agencia Nacional de Hidrocarburos (ANH)** y **Yacimientos Petrolíferos Fiscales Bolivianos (YPFB)**.

El repositorio mantiene sus series semanales en CSV en la raíz y publica su capa de conocimiento semántico y contratos de datos en formato **ODKN v0.3/v0.4** (perfil normativo sobre **OKF v0.3**) dentro de [`knowledge/`](knowledge/index.md), compatible con el catálogo [`andres-chirinos/datos-bo`](https://github.com/andres-chirinos/datos-bo) (`subpath: knowledge`).

## Conjuntos de datos

Los archivos crudos se particionan semanalmente con formato `YYYYWW.csv` (zona horaria `America/La_Paz`, UTC-4):

| Conjunto | Ruta | Fuente | Estado y frecuencia |
| --- | --- | --- | --- |
| **ANH Abastecimiento** | `data_abastecimiento/{YYYYWW}.csv` | Portal Abastecimiento ANH (`/api/estaciones`) | Activo, captura horaria (`PT1H`), incluye saldos en litros y coordenadas |
| **Catálogo de estaciones** | `stations.csv` | Portal Abastecimiento ANH | Activo, consolidado único por `id_eess_saldo` |
| **ANH Saldos discretos (v2)** | `data_discrete/{YYYYWW}.csv` | API móvil ANH v2 (`WSMobile/v2`) | Activo, captura horaria (`PT1H`), estado discreto (`bajo`, `medio`, `alto`) |
| **ANH Saldos históricos (v1)** | `data/{YYYYWW}.csv` | API móvil ANH v1 (descontinuada) | Histórico congelado (`202511.csv` – `202631.csv`) |
| **YPFB Despachos** | `data_ypfb/despachos/{YYYYWW}.csv` | Portal público YPFB (`consulta.ypfb.gob.bo`) | Activo, captura horaria (`PT1H`) con deduplicación |
| **YPFB Programación** | `data_ypfb/programacion/{YYYYWW}.csv` | Portal público YPFB (`consulta.ypfb.gob.bo`) | Activo, captura horaria (`PT1H`) con deduplicación |
| **YPFB Resumen distrital** | `data_ypfb/resumen/{YYYYWW}.csv` | Portal público YPFB (`consulta.ypfb.gob.bo`) | Activo, captura horaria (`PT1H`) por distrito comercial y producto |

## Arquitectura del bundle ODKN (`knowledge/`)

La documentación y contratos viven en `knowledge/` siguiendo el perfil [ODKN v0.3/v0.4](https://github.com/andres-chirinos/odkn):

- `knowledge/index.md` y `knowledge/log.md`: portada del bundle (`okf_version: "0.3"`, `TLP:CLEAR`) y bitácora cronológica.
- `knowledge/datasets/`: `datapackage.yaml`, siete contratos Frictionless Table Schema v2.0 (`*.schema.json`) y fichas `type: Dataset` con hashes SHA-256, tamaños y cobertura temporal sincronizados automáticamente.
- `knowledge/classifications/`: vocabularios controlados (`departamentos`, `productos_anh`, `estados_saldo`, `distritos_ypfb`) con CSVs y esquemas locales.
- `knowledge/variables/`: definiciones DRY vinculadas a cada columna del contrato (`datapackage.yaml#<recurso>/<campo>`).
- `knowledge/concepts/`, `knowledge/rules/`, `knowledge/computations/`: glosario de dominio, reglas de calidad/particionado y consultas reproducibles en DuckDB.
- `knowledge/.odkn/`: sidecars de acceso (`access/`) y políticas de consumo (`policy/`).

## Flujos independientes en GitHub Actions

El repositorio define dos flujos de trabajo en `.github/workflows/`:

1. **[`update-anh-saldos.yml`](.github/workflows/update-anh-saldos.yml)** (programado cada hora en el minuto `:17` y ejecutable manualmente con `workflow_dispatch`):
   - **Job `extract` (matriz en paralelo con `fail-fast: false`)**: ejecuta los tres extractores en jobs totalmente aislados:
     - `anh-discrete` (`python update/update.py`)
     - `anh-abastecimiento` (`python update/update_abastecimiento.py --update-stations`)
     - `ypfb` (`python update/update_ypfb.py`)
   - Si una API falla (por ejemplo un `503` en YPFB o un corte parcial en un departamento/producto de ANH), los demás flujos siguen ejecutándose y suben únicamente sus archivos modificados como artefactos `flow-<nombre>`.
   - Además, el parámetro `flows` de `workflow_dispatch` permite ejecutar `all` o cualquier subconjunto separado por comas (por ejemplo `anh-abastecimiento,ypfb`).
   - **Job `publish` (`needs: extract`, `if: always()`)**: descarga todos los artefactos de los flujos exitosos, ejecuta `python update/sync_odkn.py` para refrescar determinísticamente los hashes SHA-256, tamaños, URLs de última semana y cobertura temporal en `knowledge/`, genera un resumen en `$GITHUB_STEP_SUMMARY` y publica con reintentos seguros (`git fetch` + `git rebase`).
2. **[`validate-odkn.yml`](.github/workflows/validate-odkn.yml)** (en `push` y `pull_request` a `main`, más `workflow_dispatch`):
   - Ejecuta la suite de pruebas unitarias (`pytest -v`).
   - Verifica la conformidad estricta de `knowledge/` frente a OKF v0.3 y ODKN v0.3/v0.4 (`validate.py --strict`, `odkn validate --check-crosswalk --strict`, `odkn check-crosswalk --strict` y `odkn verify --all --min-trust discovery`).

## Ejecución local

Instalar dependencias (Python 3.12+ / 3.13):

```bash
pip install -r update/requirements.txt
```

Ejecutar cada flujo de actualización de forma independiente:

```bash
python update/update.py
python update/update_abastecimiento.py --update-stations
python update/update_ypfb.py
```

Sincronizar los metadatos ODKN en `knowledge/` (o verificar sin escribir usando `--check`):

```bash
python update/sync_odkn.py
python update/sync_odkn.py --check
```

## Pruebas y validación ODKN

Ejecutar pruebas unitarias:

```bash
pip install pytest
pytest -v
```

Validar el bundle `knowledge/` con las herramientas oficiales de `andres-chirinos/odkn`:

```bash
git clone --depth 1 https://github.com/andres-chirinos/odkn.git /tmp/odkn-ref
pip install -e /tmp/odkn-ref/usecases/odkn/python

python3 /tmp/odkn-ref/skills/okf-generate/scripts/validate.py --strict knowledge
odkn validate knowledge --check-crosswalk --strict --json
odkn check-crosswalk knowledge --strict --json
odkn verify knowledge --all --min-trust discovery --json
```

## Licencia

Los metadatos y documentación del bundle ODKN se publican bajo licencia **CC-BY-4.0**. Los datos provienen de servicios públicos de la ANH y YPFB.