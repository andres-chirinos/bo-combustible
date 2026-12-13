import json
from pathlib import Path
import sys

import yaml

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR / "update") not in sys.path:
    sys.path.insert(0, str(ROOT_DIR / "update"))

import sync_odkn  # noqa: E402


def _write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8", newline="\n")


def _build_synthetic_repo(root: Path) -> None:
    # Weekly CSVs and stations.csv
    _write(
        root / "data_abastecimiento" / "202648.csv",
        "fecha_actualizacion,id_eess,saldo_litros\n2026-10-01 00:17:31,100,5000\n",
    )
    _write(
        root / "data_abastecimiento" / "202649.csv",
        "fecha_actualizacion,id_eess,saldo_litros\n2026-12-12 21:19:53,100,7000\n",
    )
    _write(
        root / "stations.csv",
        "id_eess_saldo,nombreEstacion,id_departamento\n100,ESTACION DEMO,1\n",
    )
    _write(
        root / "data_discrete" / "202633.csv",
        "fecha_actualizacion,id_eess,saldo_estado\n2026-08-20 12:32:58,100,alto\n",
    )
    _write(
        root / "data_discrete" / "202649.csv",
        "fecha_actualizacion,id_eess,saldo_estado\n2026-12-12 21:19:05,100,medio\n",
    )
    _write(
        root / "data" / "202511.csv",
        "fecha_actualizacion,id_eess,saldo_octano\n2025-03-18 15:46:27,100,3000.0\n",
    )
    _write(
        root / "data" / "202631.csv",
        "fecha_actualizacion,id_eess,saldo_octano\n2026-08-09 22:35:29,100,4000.0\n",
    )
    for section in ("despachos", "programacion", "resumen"):
        _write(
            root / "data_ypfb" / section / "202639.csv",
            "fecha_captura,fecha_datos,distrito_id\n2026-10-01 00:24:20,2026-09-30,11\n",
        )
        _write(
            root / "data_ypfb" / section / "202649.csv",
            "fecha_captura,fecha_datos,distrito_id\n2026-12-12 21:19:55,2026-12-12,11\n",
        )

    kb = root / "knowledge"
    # Classification
    _write(kb / "classifications" / "departamentos.csv", "code,label\n1,Chuquisaca\n")
    _write(
        kb / "classifications" / "classification.schema.json",
        json.dumps({"fields": [{"name": "code", "type": "string"}]}, indent=2) + "\n",
    )
    _write(
        kb / "classifications" / "departamentos.md",
        "---\n"
        "type: Classification\n"
        "title: Departamentos\n"
        "x-odkn:\n"
        "  contracts:\n"
        "    - standard: tableschema/2.0\n"
        "      path: /classifications/classification.schema.json\n"
        "      sha256: stale\n"
        "  distributions:\n"
        "    - path: /classifications/departamentos.csv\n"
        "      media_type: text/csv\n"
        "      format: csv\n"
        "      sha256: stale\n"
        "      byte_size: 1\n"
        "---\n"
        "# Departamentos\n\nCuerpo narrativo preservado.\n",
    )

    # Datasets datapackage + schemas (intentionally stale week 202648)
    _write(
        kb / "datasets" / "datapackage.yaml",
        "name: bo-combustible\n"
        "resources:\n"
        "  - name: saldos_abastecimiento\n"
        "    path: https://raw.githubusercontent.com/sociedatos/bo-combustible/main/data_abastecimiento/202648.csv\n"
        "    schema: saldos_abastecimiento.schema.json\n"
        "  - name: estaciones\n"
        "    path: https://raw.githubusercontent.com/sociedatos/bo-combustible/main/stations.csv\n"
        "    schema: estaciones.schema.json\n"
        "  - name: saldos_discretos\n"
        "    path: https://raw.githubusercontent.com/sociedatos/bo-combustible/main/data_discrete/202648.csv\n"
        "    schema: saldos_discretos.schema.json\n"
        "  - name: saldos_historicos\n"
        "    path: https://raw.githubusercontent.com/sociedatos/bo-combustible/main/data/202631.csv\n"
        "    schema: saldos_historicos.schema.json\n"
        "  - name: ypfb_despachos\n"
        "    path: https://raw.githubusercontent.com/sociedatos/bo-combustible/main/data_ypfb/despachos/202648.csv\n"
        "    schema: ypfb_despachos.schema.json\n"
        "  - name: ypfb_programacion\n"
        "    path: https://raw.githubusercontent.com/sociedatos/bo-combustible/main/data_ypfb/programacion/202648.csv\n"
        "    schema: ypfb_programacion.schema.json\n"
        "  - name: ypfb_resumen\n"
        "    path: https://raw.githubusercontent.com/sociedatos/bo-combustible/main/data_ypfb/resumen/202648.csv\n"
        "    schema: ypfb_resumen.schema.json\n",
    )
    for schema_name in (
        "saldos_abastecimiento",
        "estaciones",
        "saldos_discretos",
        "saldos_historicos",
        "ypfb_despachos",
        "ypfb_programacion",
        "ypfb_resumen",
    ):
        _write(kb / "datasets" / f"{schema_name}.schema.json", '{"fields": []}\n')

    # Dataset markdown concepts
    _write(
        kb / "datasets" / "anh_abastecimiento.md",
        "---\n"
        "type: Dataset\n"
        "title: ANH Abastecimiento\n"
        "generated:\n"
        "  by: bo-combustible-etl/0.3\n"
        "  at: '2026-12-01T00:00:00Z'\n"
        "x-odkn:\n"
        "  coverage:\n"
        "    temporal:\n"
        "      start: '2026-10-01'\n"
        "      end: '2026-12-01'\n"
        "      accrual_periodicity: PT1H\n"
        "  metadata:\n"
        "    - standard: datapackage/2.0\n"
        "      path: /datasets/datapackage.yaml\n"
        "      sha256: stale\n"
        "  contracts:\n"
        "    - standard: tableschema/2.0\n"
        "      path: /datasets/saldos_abastecimiento.schema.json\n"
        "      sha256: stale\n"
        "  distributions:\n"
        "    - ref: https://raw.githubusercontent.com/sociedatos/bo-combustible/main/data_abastecimiento/202648.csv\n"
        "      media_type: text/csv\n"
        "      format: csv\n"
        "      sha256: stale\n"
        "      byte_size: 1\n"
        "    - ref: https://raw.githubusercontent.com/sociedatos/bo-combustible/main/stations.csv\n"
        "      media_type: text/csv\n"
        "      format: csv\n"
        "      sha256: stale\n"
        "      byte_size: 1\n"
        "---\n"
        "# ANH Abastecimiento\n\nTexto intacto.\n",
    )
    _write(
        kb / "datasets" / "anh_saldos_discretos.md",
        "---\n"
        "type: Dataset\n"
        "title: ANH Saldos Discretos\n"
        "generated:\n"
        "  by: bo-combustible-etl/0.3\n"
        "  at: '2026-12-01T00:00:00Z'\n"
        "x-odkn:\n"
        "  coverage:\n"
        "    temporal:\n"
        "      start: '2026-08-20'\n"
        "      end: '2026-12-01'\n"
        "  metadata:\n"
        "    - standard: datapackage/2.0\n"
        "      path: /datasets/datapackage.yaml\n"
        "      sha256: stale\n"
        "  distributions:\n"
        "    - ref: https://raw.githubusercontent.com/sociedatos/bo-combustible/main/data_discrete/202648.csv\n"
        "      media_type: text/csv\n"
        "      format: csv\n"
        "      sha256: stale\n"
        "      byte_size: 1\n"
        "---\n"
        "# ANH Discretos\n",
    )
    _write(
        kb / "datasets" / "anh_saldos_historicos.md",
        "---\n"
        "type: Dataset\n"
        "title: ANH Saldos Históricos\n"
        "generated:\n"
        "  by: bo-combustible-etl/0.3\n"
        "  at: '2026-12-01T00:00:00Z'\n"
        "x-odkn:\n"
        "  coverage:\n"
        "    temporal:\n"
        "      start: '2025-03-18'\n"
        "      end: '2026-08-09'\n"
        "  metadata:\n"
        "    - standard: datapackage/2.0\n"
        "      path: /datasets/datapackage.yaml\n"
        "      sha256: stale\n"
        "  distributions:\n"
        "    - ref: https://raw.githubusercontent.com/sociedatos/bo-combustible/main/data/202631.csv\n"
        "      media_type: text/csv\n"
        "      format: csv\n"
        "      sha256: stale\n"
        "      byte_size: 1\n"
        "---\n"
        "# ANH Históricos\n",
    )
    _write(
        kb / "datasets" / "ypfb_despachos_programacion.md",
        "---\n"
        "type: Dataset\n"
        "title: YPFB Despachos y Programación\n"
        "generated:\n"
        "  by: bo-combustible-etl/0.3\n"
        "  at: '2026-12-01T00:00:00Z'\n"
        "x-odkn:\n"
        "  coverage:\n"
        "    temporal:\n"
        "      start: '2026-09-30'\n"
        "      end: '2026-12-01'\n"
        "  metadata:\n"
        "    - standard: datapackage/2.0\n"
        "      path: /datasets/datapackage.yaml\n"
        "      sha256: stale\n"
        "  distributions:\n"
        "    - ref: https://raw.githubusercontent.com/sociedatos/bo-combustible/main/data_ypfb/despachos/202648.csv\n"
        "      media_type: text/csv\n"
        "      format: csv\n"
        "      sha256: stale\n"
        "      byte_size: 1\n"
        "    - ref: https://raw.githubusercontent.com/sociedatos/bo-combustible/main/data_ypfb/programacion/202648.csv\n"
        "      media_type: text/csv\n"
        "      format: csv\n"
        "      sha256: stale\n"
        "      byte_size: 1\n"
        "    - ref: https://raw.githubusercontent.com/sociedatos/bo-combustible/main/data_ypfb/resumen/202648.csv\n"
        "      media_type: text/csv\n"
        "      format: csv\n"
        "      sha256: stale\n"
        "      byte_size: 1\n"
        "---\n"
        "# YPFB\n",
    )

    # Access sidecars
    _write(
        kb / ".odkn" / "access" / "datasets" / "anh_abastecimiento.access.json",
        json.dumps(
            {
                "schema_version": "0.3",
                "concept_id": "datasets/anh_abastecimiento",
                "resources": [
                    {
                        "id": "saldos-abastecimiento-latest-csv",
                        "access_kind": "tabular-descriptor",
                        "distribution_ref": "https://raw.githubusercontent.com/sociedatos/bo-combustible/main/data_abastecimiento/202648.csv",
                        "contract_ref": "datasets/saldos_abastecimiento.schema.json",
                        "connector_id": "duckdb-tabular",
                        "max_bytes_hint": 500,
                    },
                    {
                        "id": "estaciones-csv",
                        "access_kind": "tabular-descriptor",
                        "distribution_ref": "https://raw.githubusercontent.com/sociedatos/bo-combustible/main/stations.csv",
                        "contract_ref": "datasets/estaciones.schema.json",
                        "connector_id": "duckdb-tabular",
                        "max_bytes_hint": 500,
                    },
                ],
            },
            indent=2,
        )
        + "\n",
    )
    _write(
        kb / ".odkn" / "access" / "datasets" / "ypfb_despachos_programacion.access.json",
        json.dumps(
            {
                "schema_version": "0.3",
                "concept_id": "datasets/ypfb_despachos_programacion",
                "resources": [
                    {
                        "id": "ypfb-despachos-latest-csv",
                        "access_kind": "tabular-descriptor",
                        "distribution_ref": "https://raw.githubusercontent.com/sociedatos/bo-combustible/main/data_ypfb/despachos/202648.csv",
                        "contract_ref": "datasets/ypfb_despachos.schema.json",
                        "connector_id": "duckdb-tabular",
                        "max_bytes_hint": 500,
                    },
                    {
                        "id": "ypfb-programacion-latest-csv",
                        "access_kind": "tabular-descriptor",
                        "distribution_ref": "https://raw.githubusercontent.com/sociedatos/bo-combustible/main/data_ypfb/programacion/202648.csv",
                        "contract_ref": "datasets/ypfb_programacion.schema.json",
                        "connector_id": "duckdb-tabular",
                        "max_bytes_hint": 500,
                    },
                    {
                        "id": "ypfb-resumen-latest-csv",
                        "access_kind": "tabular-descriptor",
                        "distribution_ref": "https://raw.githubusercontent.com/sociedatos/bo-combustible/main/data_ypfb/resumen/202648.csv",
                        "contract_ref": "datasets/ypfb_resumen.schema.json",
                        "connector_id": "duckdb-tabular",
                        "max_bytes_hint": 500,
                    },
                ],
            },
            indent=2,
        )
        + "\n",
    )


def _read_frontmatter(md_path: Path):
    text = md_path.read_text(encoding="utf-8")
    _, fm_raw, body = text.split("---\n", 2)
    return yaml.safe_load(fm_raw), body


def test_sync_odkn_check_mode_and_full_sync_idempotency(tmp_path):
    _build_synthetic_repo(tmp_path)

    # --check detects drift without modifying files
    before_dp = (tmp_path / "knowledge" / "datasets" / "datapackage.yaml").read_text(encoding="utf-8")
    rc = sync_odkn.main(["--repo-root", str(tmp_path), "--check"])
    assert rc == 1
    assert (tmp_path / "knowledge" / "datasets" / "datapackage.yaml").read_text(encoding="utf-8") == before_dp

    # Apply sync
    res = sync_odkn.sync_bundle(tmp_path, now_iso="2026-12-13T05:00:00Z")
    assert "knowledge/datasets/datapackage.yaml" in res["updated_files"]
    assert "knowledge/datasets/anh_abastecimiento.md" in res["updated_files"]
    assert "knowledge/classifications/departamentos.md" in res["updated_files"]
    assert "knowledge/.odkn/access/datasets/anh_abastecimiento.access.json" in res["updated_files"]

    # Verify datapackage.yaml updated to 202649
    dp = yaml.safe_load((tmp_path / "knowledge" / "datasets" / "datapackage.yaml").read_text(encoding="utf-8"))
    by_name = {r["name"]: r["path"] for r in dp["resources"]}
    assert by_name["saldos_abastecimiento"].endswith("/data_abastecimiento/202649.csv")
    assert by_name["saldos_discretos"].endswith("/data_discrete/202649.csv")
    assert by_name["ypfb_despachos"].endswith("/data_ypfb/despachos/202649.csv")

    # Verify dataset frontmatter & untouched prose body & no verified[]
    fm, body = _read_frontmatter(tmp_path / "knowledge" / "datasets" / "anh_abastecimiento.md")
    assert "verified" not in fm
    assert fm["generated"] == {"by": "bo-combustible-etl/0.3", "at": "2026-12-13T05:00:00Z"}
    assert fm["x-odkn"]["coverage"]["temporal"]["start"] == "2026-10-01"
    assert fm["x-odkn"]["coverage"]["temporal"]["end"] == "2026-12-12"
    assert fm["x-odkn"]["metadata"][0]["sha256"] == sync_odkn.sha256_file(
        tmp_path / "knowledge" / "datasets" / "datapackage.yaml"
    )
    assert fm["x-odkn"]["distributions"][0]["ref"].endswith("/data_abastecimiento/202649.csv")
    assert fm["x-odkn"]["distributions"][0]["sha256"] == sync_odkn.sha256_file(
        tmp_path / "data_abastecimiento" / "202649.csv"
    )
    assert body == "# ANH Abastecimiento\n\nTexto intacto.\n"

    # Verify access sidecar updated
    acc = json.loads(
        (tmp_path / "knowledge" / ".odkn" / "access" / "datasets" / "anh_abastecimiento.access.json").read_text(
            encoding="utf-8"
        )
    )
    assert acc["resources"][0]["distribution_ref"].endswith("/data_abastecimiento/202649.csv")
    assert acc["resources"][0]["max_bytes_hint"] == sync_odkn.MIN_MAX_BYTES_HINT

    # Second run is 100% idempotent and preserves generated.at
    res2 = sync_odkn.sync_bundle(tmp_path, now_iso="2026-12-13T06:00:00Z")
    assert res2["updated_files"] == []
    fm2, _ = _read_frontmatter(tmp_path / "knowledge" / "datasets" / "anh_abastecimiento.md")
    assert fm2["generated"]["at"] == "2026-12-13T05:00:00Z"
    assert sync_odkn.main(["--repo-root", str(tmp_path), "--check"]) == 0


def test_sync_odkn_detects_new_weekly_csv(tmp_path):
    _build_synthetic_repo(tmp_path)
    sync_odkn.sync_bundle(tmp_path, now_iso="2026-12-13T05:00:00Z")

    # Add a brand new week 202650 for YPFB
    _write(
        tmp_path / "data_ypfb" / "despachos" / "202650.csv",
        "fecha_captura,fecha_datos,distrito_id\n2026-12-14 08:00:00,2026-12-14,11\n",
    )

    assert sync_odkn.main(["--repo-root", str(tmp_path), "--check"]) == 1

    res = sync_odkn.sync_bundle(tmp_path, now_iso="2026-12-14T12:00:00Z")
    assert "knowledge/datasets/datapackage.yaml" in res["updated_files"]
    assert "knowledge/datasets/ypfb_despachos_programacion.md" in res["updated_files"]
    assert "knowledge/.odkn/access/datasets/ypfb_despachos_programacion.access.json" in res["updated_files"]

    fm, _ = _read_frontmatter(tmp_path / "knowledge" / "datasets" / "ypfb_despachos_programacion.md")
    assert fm["x-odkn"]["coverage"]["temporal"]["start"] == "2026-09-30"
    assert fm["x-odkn"]["coverage"]["temporal"]["end"] == "2026-12-14"
    assert fm["x-odkn"]["distributions"][0]["ref"].endswith("/data_ypfb/despachos/202650.csv")
    assert sync_odkn.main(["--repo-root", str(tmp_path), "--check"]) == 0


def test_sync_odkn_header_only_latest_csv_does_not_regress_temporal_end(tmp_path):
    _build_synthetic_repo(tmp_path)
    sync_odkn.sync_bundle(tmp_path, now_iso="2026-12-13T05:00:00Z")

    # Simulate header-only latest weekly CSVs (e.g., YPFB section with 0 rows on week boundary)
    for section in ("despachos", "programacion", "resumen"):
        _write(
            tmp_path / "data_ypfb" / section / "202650.csv",
            "fecha_captura,fecha_datos,distrito_id\n",
        )
    _write(
        tmp_path / "data_abastecimiento" / "202650.csv",
        "fecha_actualizacion,id_eess,saldo_litros\n",
    )

    sync_odkn.sync_bundle(tmp_path, now_iso="2026-12-14T00:00:00Z")

    fm_ypfb, _ = _read_frontmatter(tmp_path / "knowledge" / "datasets" / "ypfb_despachos_programacion.md")
    assert fm_ypfb["x-odkn"]["coverage"]["temporal"]["start"] == "2026-09-30"
    assert fm_ypfb["x-odkn"]["coverage"]["temporal"]["end"] == "2026-12-12"

    fm_abast, _ = _read_frontmatter(tmp_path / "knowledge" / "datasets" / "anh_abastecimiento.md")
    assert fm_abast["x-odkn"]["coverage"]["temporal"]["start"] == "2026-10-01"
    assert fm_abast["x-odkn"]["coverage"]["temporal"]["end"] == "2026-12-12"

