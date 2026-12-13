import inspect
import json
from pathlib import Path
import sys
from unittest.mock import MagicMock

import pandas as pd
import pytest
import requests

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR / "update") not in sys.path:
    sys.path.insert(0, str(ROOT_DIR / "update"))

import update as anh_discrete  # noqa: E402
import update_abastecimiento as anh_abast  # noqa: E402
import update_ypfb as ypfb  # noqa: E402


class _FakeResponse:
    def __init__(self, payload=None, status_code=200, error=None):
        self._payload = payload
        self.status_code = status_code
        self._error = error

    def raise_for_status(self):
        if self._error is not None:
            raise self._error

    def json(self):
        return self._payload


def _discrete_row(station_id=1001):
    return {
        "id": station_id,
        "updated_at": "2026-12-12 10:00:00.000",
        "fecha_ultima_venta": "2026-12-12 09:55:00",
        "despacho_en_curso": False,
        "fecha_hora_despacho": None,
        "saldo_estado": "alto",
        "con_venta": True,
    }


def _abast_row(station_id=2001, dept_id=1, saldo=12000):
    return {
        "id": station_id,
        "updated_at": "2026-12-12 10:00:00",
        "saldo_litros": saldo,
        "saldo_estado": "alto",
        "con_venta": True,
        "fecha_ultima_venta": "2026-12-12 09:50:00",
        "despacho_en_curso": False,
        "fecha_hora_despacho": None,
        "seguimiento_id": None,
        "nombre": f"ESTACION {station_id}",
        "direccion": "AV. PRINCIPAL 123",
        "zona": "CENTRAL",
        "departamento_id": dept_id,
        "lat": -17.78,
        "lng": -63.18,
    }


# ---------------------------------------------------------------------------
# update.py (ANH discrete v2)
# ---------------------------------------------------------------------------


def test_discrete_fetch_stations_raises_after_retries(monkeypatch):
    monkeypatch.setattr(anh_discrete.time, "sleep", lambda _: None)
    session = MagicMock()
    session.get.side_effect = requests.ConnectionError("timeout")

    with pytest.raises(RuntimeError, match="Could not download department 1 product 0"):
        anh_discrete.fetch_stations(session, 1, 0)

    assert session.get.call_count == anh_discrete.RETRY


def test_discrete_download_snapshot_partial_slice_resilience(monkeypatch, capsys):
    monkeypatch.setattr(anh_discrete.time, "sleep", lambda _: None)

    class FakeSession:
        def __init__(self):
            self.headers = {}

        def __enter__(self):
            return self

        def __exit__(self, exc_type, exc, tb):
            return False

        def get(self, url, params=None, timeout=None):
            dept = params["departamento"]
            prod = params["producto"]
            if (dept, prod) == (1, 0):
                raise requests.ConnectionError("transient outage")
            if (dept, prod) == (2, 1):
                return _FakeResponse({"strMensaje": "OK", "oResultado": [_discrete_row(1002)]})
            return _FakeResponse({"strMensaje": "OK", "oResultado": []})

    monkeypatch.setattr(anh_discrete.requests, "Session", FakeSession)

    snapshot = anh_discrete.download_snapshot(now="2026-12-12 11:00:00")
    captured = capsys.readouterr().out

    assert "[!] warning:" in captured
    assert len(snapshot) == 1
    assert list(snapshot.columns) == anh_discrete.OUTPUT_COLUMNS
    assert int(snapshot.loc[0, "id_eess"]) == 1002
    assert int(snapshot.loc[0, "id_producto_abs"]) == 1


def test_discrete_download_snapshot_all_fail_raises(monkeypatch):
    monkeypatch.setattr(anh_discrete.time, "sleep", lambda _: None)

    class AlwaysFailSession:
        def __init__(self):
            self.headers = {}

        def __enter__(self):
            return self

        def __exit__(self, exc_type, exc, tb):
            return False

        def get(self, url, params=None, timeout=None):
            raise requests.Timeout("down")

    monkeypatch.setattr(anh_discrete.requests, "Session", AlwaysFailSession)

    with pytest.raises(RuntimeError, match="The API returned no station data"):
        anh_discrete.download_snapshot(now="2026-12-12 11:00:00")


# ---------------------------------------------------------------------------
# update_abastecimiento.py (ANH Abastecimiento)
# ---------------------------------------------------------------------------


def test_abast_fetch_stations_raises_after_retries(monkeypatch):
    monkeypatch.setattr(anh_abast.time, "sleep", lambda _: None)
    session = MagicMock()
    session.get.side_effect = requests.HTTPError("503")

    with pytest.raises(RuntimeError, match="Could not download department 3 product 2"):
        anh_abast.fetch_stations(session, 3, 2)

    assert session.get.call_count == anh_abast.RETRY


def test_abast_download_snapshot_partial_slice_resilience(monkeypatch, capsys):
    monkeypatch.setattr(anh_abast.time, "sleep", lambda _: None)

    class FakeSession:
        def __init__(self):
            self.headers = {}

        def __enter__(self):
            return self

        def __exit__(self, exc_type, exc, tb):
            return False

        def get(self, url, params=None, timeout=None):
            dept = params["departamento"]
            prod = params["producto"]
            if (dept, prod) == (1, 0):
                raise requests.ConnectionError("503 error")
            if (dept, prod) == (7, 0):
                return _FakeResponse({"strMensaje": "OK", "oResultado": [_abast_row(2007, dept_id=7)]})
            return _FakeResponse({"strMensaje": "OK", "oResultado": []})

    monkeypatch.setattr(anh_abast.requests, "Session", FakeSession)

    snapshot = anh_abast.download_snapshot(now="2026-12-12 11:30:00")
    captured = capsys.readouterr().out

    assert "[!] warning:" in captured
    assert len(snapshot) == 1
    assert list(snapshot.columns) == anh_abast.OUTPUT_COLUMNS
    assert int(snapshot.loc[0, "id_eess"]) == 2007
    assert int(snapshot.loc[0, "departamento_id"]) == 7


def test_abast_download_snapshot_all_fail_raises(monkeypatch):
    monkeypatch.setattr(anh_abast.time, "sleep", lambda _: None)

    class AlwaysFailSession:
        def __init__(self):
            self.headers = {}

        def __enter__(self):
            return self

        def __exit__(self, exc_type, exc, tb):
            return False

        def get(self, url, params=None, timeout=None):
            raise requests.ConnectionError("offline")

    monkeypatch.setattr(anh_abast.requests, "Session", AlwaysFailSession)

    with pytest.raises(RuntimeError, match="The API returned no station data"):
        anh_abast.download_snapshot(now="2026-12-12 11:30:00")


def test_abast_format_snapshot_dedupes_and_parses_dates():
    row_old = _abast_row(2001, dept_id=1, saldo=1000)
    row_old["producto_id"] = 0
    row_new = _abast_row(2001, dept_id=1, saldo=5500)
    row_new["producto_id"] = 0

    snap = anh_abast.format_snapshot([row_old, row_new], now="2026-12-12 12:00:00")
    assert len(snap) == 1
    assert list(snap.columns) == anh_abast.OUTPUT_COLUMNS
    assert snap.loc[0, "saldo_litros"] == 5500
    assert pd.notna(snap.loc[0, "fecha_actualizacion_sistema"])


def test_abast_update_stations_store_merges_and_sorts(tmp_path):
    stations_csv = tmp_path / "stations.csv"
    existing = pd.DataFrame(
        [
            {
                "id_eess_saldo": 100,
                "id_entidad": 5000.0,
                "latitud": -16.5,
                "longitud": -68.15,
                "nombreEstacion": "EXISTENTE",
                "direccion": "DIR 1",
                "id_departamento": 2,
            }
        ]
    )
    existing.to_csv(stations_csv, index=False)

    r1 = _abast_row(100, dept_id=2)
    r1["producto_id"] = 0
    r2 = _abast_row(50, dept_id=1)
    r2["producto_id"] = 0
    snap = anh_abast.format_snapshot([r1, r2], now="2026-12-12 12:00:00")

    out = anh_abast.update_stations_store(snap, stations_file=stations_csv)
    assert out == stations_csv

    merged = pd.read_csv(stations_csv)
    assert list(merged["id_eess_saldo"]) == [50, 100]
    assert merged.loc[merged["id_eess_saldo"] == 100, "nombreEstacion"].iloc[0] == "EXISTENTE"
    assert merged.loc[merged["id_eess_saldo"] == 50, "nombreEstacion"].iloc[0] == "ESTACION 50"


# ---------------------------------------------------------------------------
# update_ypfb.py (YPFB)
# ---------------------------------------------------------------------------


def _sample_ypfb_payload(vol_prog=15000.0, desp_qty=15000.0):
    return {
        "fecha_datos": "2026-12-12",
        "distritos": [
            {"id": 11, "codigo": "AMZ", "nombre": "Amazonico"},
        ],
        "datos": {
            "11": {
                "Diesel": {
                    "resumen": {
                        "litros_programados": vol_prog,
                        "litros_despachados": desp_qty,
                        "litros_pendientes_confirmacion": 0.0,
                    },
                    "despachos": [
                        {
                            "producto_despachado": "DIESEL OIL",
                            "familia": "Diesel Oil Nacional",
                            "familia_codigo": "DIESEL_NACIONAL",
                            "cliente": "YPFB",
                            "estacion": "ESTACION DEMO",
                            "placa_despacho": "1234-ABC",
                            "cantidad_despachada": desp_qty,
                            "unidad": "L",
                            "fecha_despacho_programado": "2026-12-12",
                            "fecha_despacho_efectivo": "2026-12-12",
                            "fecha_despacho_efectivo_hora": "2026-12-12T10:00:00-04:00",
                            "despacho_confirmado": True,
                            "fecha_despacho_difiere_de_programado": False,
                            "ambito": "Ciudad",
                            "grupo": "",
                            "gps": False,
                        }
                    ],
                    "programacion": [
                        {
                            "producto": "DIESEL OIL NACIONAL EESS",
                            "familia": "Diesel Oil Nacional",
                            "familia_codigo": "DIESEL_NACIONAL",
                            "cliente": "ESTACION DEMO",
                            "volumen_programado": vol_prog,
                            "canal": "VENTAS",
                            "grupo": "",
                            "atendida": False,
                        }
                    ],
                }
            }
        },
    }


def test_ypfb_extract_payload_from_html():
    payload = _sample_ypfb_payload()
    html = (
        '<html><body><script type="application/json" id="datos-publicos">'
        + json.dumps(payload)
        + "</script></body></html>"
    )
    assert ypfb.extract_payload_from_html(html) == payload

    with pytest.raises(ValueError, match="datos-publicos"):
        ypfb.extract_payload_from_html("<html><body>sin datos</body></html>")


def test_ypfb_process_and_dedupe_without_fecha_programacion(tmp_path):
    source_code = inspect.getsource(ypfb.update_ypfb_store)
    assert "fecha_programacion" not in source_code

    p1 = _sample_ypfb_payload(vol_prog=15000.0, desp_qty=15000.0)
    df_desp1, df_prog1, df_res1, now1 = ypfb.process_payload(p1, now="2026-12-12 10:00:00")
    assert list(df_desp1.columns) == ypfb.DESPACHOS_COLUMNS
    assert list(df_prog1.columns) == ypfb.PROGRAMACION_COLUMNS
    assert list(df_res1.columns) == ypfb.RESUMEN_COLUMNS

    ypfb.update_ypfb_store(df_desp1, df_prog1, df_res1, now1, data_dir=tmp_path)

    # Second run with updated volume & atendida=True for the same programacion key
    p2 = _sample_ypfb_payload(vol_prog=20000.0, desp_qty=20000.0)
    p2["datos"]["11"]["Diesel"]["programacion"][0]["atendida"] = True
    df_desp2, df_prog2, df_res2, now2 = ypfb.process_payload(p2, now="2026-12-12 11:00:00")

    fn_desp, fn_prog, fn_res = ypfb.update_ypfb_store(
        df_desp2, df_prog2, df_res2, now2, data_dir=tmp_path
    )

    desp_stored = pd.read_csv(fn_desp)
    prog_stored = pd.read_csv(fn_prog)
    res_stored = pd.read_csv(fn_res)

    assert len(desp_stored) == 1
    assert desp_stored.loc[0, "cantidad_despachada"] == 20000.0

    assert len(prog_stored) == 1
    assert prog_stored.loc[0, "volumen_programado"] == 20000.0
    assert bool(prog_stored.loc[0, "atendida"]) is True

    assert len(res_stored) == 1
    assert res_stored.loc[0, "litros_programados"] == 20000.0
