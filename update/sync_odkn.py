"""Deterministic ODKN v0.3/v0.4 metadata synchronizer for bo-combustible.

Recalculates SHA-256 checksums, distribution byte sizes, latest weekly CSV URLs,
temporal coverage bounds, and `.odkn/access/` descriptors inside `knowledge/`
without altering Markdown prose bodies or ever writing `verified[]`.
"""

from __future__ import annotations

import argparse
import csv
from datetime import date, datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import sys
from typing import Any

import yaml


DEFAULT_REPO_SLUG = "sociedatos/bo-combustible"
DEFAULT_BUNDLE_DIR = "knowledge"
DEFAULT_GENERATED_BY = "bo-combustible-etl/0.3"
MIN_MAX_BYTES_HINT = 1048576

_FRONTMATTER_RE = re.compile(r"^---\n(.*?)\n---\n(.*)$", re.S)
_DATE_PREFIX_RE = re.compile(r"^\d{4}-\d{2}-\d{2}")
_WEEKLY_STEM_RE = re.compile(r"^\d{6}$")

# Logical resource name -> (repo-relative path, is_weekly_directory)
RESOURCE_SOURCES: dict[str, tuple[str, bool]] = {
    "saldos_abastecimiento": ("data_abastecimiento", True),
    "estaciones": ("stations.csv", False),
    "saldos_discretos": ("data_discrete", True),
    "saldos_historicos": ("data", True),
    "ypfb_despachos": ("data_ypfb/despachos", True),
    "ypfb_programacion": ("data_ypfb/programacion", True),
    "ypfb_resumen": ("data_ypfb/resumen", True),
}

# Dataset Markdown filename -> distribution matchers & temporal coverage sources
DATASET_SPECS: dict[str, dict[str, Any]] = {
    "anh_abastecimiento.md": {
        "distributions": [
            (re.compile(r"/data_abastecimiento/[^/]+\.csv$"), "saldos_abastecimiento"),
            (re.compile(r"/stations\.csv$"), "estaciones"),
        ],
        "temporal": [
            ("data_abastecimiento", "fecha_actualizacion"),
        ],
    },
    "anh_saldos_discretos.md": {
        "distributions": [
            (re.compile(r"/data_discrete/[^/]+\.csv$"), "saldos_discretos"),
        ],
        "temporal": [
            ("data_discrete", "fecha_actualizacion"),
        ],
    },
    "anh_saldos_historicos.md": {
        "distributions": [
            (re.compile(r"/data/[^/]+\.csv$"), "saldos_historicos"),
        ],
        "temporal": [
            ("data", "fecha_actualizacion"),
        ],
    },
    "ypfb_despachos_programacion.md": {
        "distributions": [
            (re.compile(r"/data_ypfb/despachos/[^/]+\.csv$"), "ypfb_despachos"),
            (re.compile(r"/data_ypfb/programacion/[^/]+\.csv$"), "ypfb_programacion"),
            (re.compile(r"/data_ypfb/resumen/[^/]+\.csv$"), "ypfb_resumen"),
        ],
        "temporal": [
            ("data_ypfb/despachos", "fecha_datos"),
            ("data_ypfb/programacion", "fecha_datos"),
            ("data_ypfb/resumen", "fecha_datos"),
        ],
    },
}

# Access sidecar resource ID -> logical resource name
ACCESS_RESOURCE_MAP: dict[str, str] = {
    "saldos-abastecimiento-latest-csv": "saldos_abastecimiento",
    "estaciones-csv": "estaciones",
    "saldos-discretos-latest-csv": "saldos_discretos",
    "saldos-historicos-latest-csv": "saldos_historicos",
    "ypfb-despachos-latest-csv": "ypfb_despachos",
    "ypfb-programacion-latest-csv": "ypfb_programacion",
    "ypfb-resumen-latest-csv": "ypfb_resumen",
}


def utc_now_iso() -> str:
    """Return current UTC timestamp formatted as RFC 3339 without fractional seconds."""
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def sha256_bytes(data: bytes) -> str:
    """Compute lowercase hexadecimal SHA-256 digest of bytes."""
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    """Compute lowercase hexadecimal SHA-256 digest of a file."""
    hasher = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            hasher.update(chunk)
    return hasher.hexdigest()


def raw_github_url(repo_slug: str, relpath: str) -> str:
    """Build canonical raw.githubusercontent.com URL for a file on main."""
    clean_slug = repo_slug.strip("/")
    clean_rel = relpath.lstrip("/")
    return f"https://raw.githubusercontent.com/{clean_slug}/main/{clean_rel}"


def list_csv_files(directory: Path) -> list[Path]:
    """Return sorted CSV files in a directory, preferring YYYYWW.csv naming."""
    if not directory.is_dir():
        return []
    all_csvs = sorted(p for p in directory.glob("*.csv") if p.is_file())
    weekly = [p for p in all_csvs if _WEEKLY_STEM_RE.match(p.stem)]
    return weekly if weekly else all_csvs


def resolve_latest_resources(repo_root: Path) -> dict[str, Path]:
    """Resolve each logical resource to its current/latest local file path."""
    resolved: dict[str, Path] = {}
    for resource_name, (subpath, is_dir) in RESOURCE_SOURCES.items():
        target = repo_root / subpath
        if is_dir:
            csv_files = list_csv_files(target)
            if csv_files:
                resolved[resource_name] = csv_files[-1]
        elif target.is_file():
            resolved[resource_name] = target
    return resolved


def _extract_dates_from_csv(csv_path: Path, date_column: str) -> tuple[str, str] | None:
    """Fast scan of a single CSV file returning (min_date, max_date) in YYYY-MM-DD."""
    min_date: str | None = None
    max_date: str | None = None
    with csv_path.open("r", encoding="utf-8", newline="") as fh:
        reader = csv.reader(fh)
        try:
            header = next(reader)
        except StopIteration:
            return None
        try:
            col_idx = header.index(date_column)
        except ValueError:
            return None

        for row in reader:
            if col_idx >= len(row):
                continue
            val = row[col_idx].strip()
            if len(val) < 10:
                continue
            prefix = val[:10]
            if not _DATE_PREFIX_RE.match(prefix):
                continue
            if min_date is None or prefix < min_date:
                min_date = prefix
            if max_date is None or prefix > max_date:
                max_date = prefix

    if min_date is None or max_date is None:
        return None
    return min_date, max_date


def scan_temporal_bounds(
    repo_root: Path,
    sources: list[tuple[str, str]],
) -> tuple[str, str] | None:
    """Compute overall (start, end) YYYY-MM-DD dates across weekly CSVs.

    Scans forward from the earliest CSV until finding a non-empty min date and
    backward from the latest CSV until finding a non-empty max date, so a
    header-only weekly CSV never regresses temporal coverage.
    """
    starts: list[str] = []
    ends: list[str] = []

    for rel_dir, date_column in sources:
        csv_files = list_csv_files(repo_root / rel_dir)
        if not csv_files:
            continue

        for csv_path in csv_files:
            bounds = _extract_dates_from_csv(csv_path, date_column)
            if bounds is not None:
                starts.append(bounds[0])
                break

        for csv_path in reversed(csv_files):
            bounds = _extract_dates_from_csv(csv_path, date_column)
            if bounds is not None:
                ends.append(bounds[1])
                break

    if not starts or not ends:
        return None
    return min(starts), max(ends)


def _as_date_str(value: Any) -> str | None:
    if value is None:
        return None
    if isinstance(value, datetime):
        return value.date().isoformat()
    if isinstance(value, date):
        return value.isoformat()
    return str(value)


def _normalize_yaml_scalars(obj: Any) -> Any:
    """Ensure YAML-loaded dates/datetimes stay clean ISO strings on dump."""
    if isinstance(obj, dict):
        return {k: _normalize_yaml_scalars(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [_normalize_yaml_scalars(v) for v in obj]
    if isinstance(obj, datetime):
        if obj.tzinfo is not None:
            return obj.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        return obj.strftime("%Y-%m-%dT%H:%M:%SZ")
    if isinstance(obj, date):
        return obj.isoformat()
    return obj


def _update_contract_hashes(
    fm: dict[str, Any],
    bundle_root: Path,
    virtual_bytes: dict[Path, bytes] | None = None,
) -> bool:
    """Recalculate sha256 (and byte_size for distributions) on local `path:` entries."""
    changed = False
    x_odkn = fm.get("x-odkn") or {}
    virtual_bytes = virtual_bytes or {}

    for section in ("metadata", "contracts", "distributions"):
        entries = x_odkn.get(section) or []
        for entry in entries:
            local_path = entry.get("path")
            if not local_path:
                continue
            target = (bundle_root / str(local_path).lstrip("/")).resolve()
            if target in virtual_bytes:
                raw = virtual_bytes[target]
                digest = sha256_bytes(raw)
                size = len(raw)
            elif target.is_file():
                digest = sha256_file(target)
                size = target.stat().st_size
            else:
                continue

            if entry.get("sha256") != digest:
                entry["sha256"] = digest
                changed = True
            if section == "distributions" and entry.get("byte_size") != size:
                entry["byte_size"] = size
                changed = True

    return changed


def _sync_datapackage_yaml(
    datapackage_path: Path,
    repo_root: Path,
    resolved: dict[str, Path],
    repo_slug: str,
    check: bool,
) -> tuple[bool, bytes | None]:
    """Update resource `path` URLs in `datasets/datapackage.yaml` when latest CSV changes."""
    if not datapackage_path.is_file():
        return False, None

    raw_text = datapackage_path.read_text(encoding="utf-8")
    dp = yaml.safe_load(raw_text)
    if not isinstance(dp, dict):
        return False, None

    replacements: list[tuple[str, str]] = []
    changed = False
    for resource in dp.get("resources") or []:
        if not isinstance(resource, dict):
            continue
        name = resource.get("name")
        if name not in resolved:
            continue
        relpath = resolved[name].relative_to(repo_root).as_posix()
        desired_url = raw_github_url(repo_slug, relpath)
        current_url = resource.get("path")
        if current_url != desired_url:
            if isinstance(current_url, str) and current_url:
                replacements.append((current_url, desired_url))
            resource["path"] = desired_url
            changed = True

    if not changed:
        return False, None

    # Prefer targeted text replacement so existing comments/formatting are preserved.
    updated_text = raw_text
    targeted_ok = bool(replacements)
    for old_url, new_url in replacements:
        if old_url in updated_text:
            updated_text = updated_text.replace(old_url, new_url)
        else:
            targeted_ok = False
            break

    if not targeted_ok:
        updated_text = yaml.safe_dump(
            _normalize_yaml_scalars(dp),
            sort_keys=False,
            allow_unicode=True,
            width=200,
        )

    # Ensure LF endings.
    updated_text = updated_text.replace("\r\n", "\n")
    new_bytes = updated_text.encode("utf-8")
    if not check:
        datapackage_path.write_text(updated_text, encoding="utf-8", newline="\n")
    return True, new_bytes


def _replace_yaml_frontmatter(
    md_path: Path,
    updater: Any,
    check: bool,
) -> bool:
    """Read a concept `.md`, run `updater(fm)`, and rewrite preserving Markdown body."""
    text = md_path.read_text(encoding="utf-8")
    match = _FRONTMATTER_RE.match(text)
    if not match:
        raise ValueError(f"Missing YAML frontmatter in {md_path}")

    fm = yaml.safe_load(match.group(1))
    body = match.group(2)
    changed = updater(fm)
    if not changed:
        return False

    normalized = _normalize_yaml_scalars(fm)
    if "okf_version" in normalized and normalized["okf_version"] is not None:
        normalized["okf_version"] = str(normalized["okf_version"])

    dumped = yaml.safe_dump(
        normalized,
        sort_keys=False,
        allow_unicode=True,
        width=200,
    )
    new_text = f"---\n{dumped}---\n{body}".replace("\r\n", "\n")
    if not check:
        md_path.write_text(new_text, encoding="utf-8", newline="\n")
    return True


def _sync_access_sidecars(
    bundle_root: Path,
    repo_root: Path,
    resolved: dict[str, Path],
    repo_slug: str,
    check: bool,
) -> list[str]:
    """Update distribution_ref and max_bytes_hint in `.odkn/access/datasets/*.access.json`."""
    updated: list[str] = []
    access_dir = bundle_root / ".odkn" / "access" / "datasets"
    if not access_dir.is_dir():
        return updated

    for access_file in sorted(access_dir.glob("*.access.json")):
        access = json.loads(access_file.read_text(encoding="utf-8"))
        changed = False
        for res in access.get("resources") or []:
            if not isinstance(res, dict):
                continue
            res_key = ACCESS_RESOURCE_MAP.get(str(res.get("id") or ""))
            if not res_key or res_key not in resolved:
                continue
            local_file = resolved[res_key]
            relpath = local_file.relative_to(repo_root).as_posix()
            desired_url = raw_github_url(repo_slug, relpath)
            desired_hint = max(MIN_MAX_BYTES_HINT, 2 * local_file.stat().st_size)

            if res.get("distribution_ref") != desired_url:
                res["distribution_ref"] = desired_url
                changed = True
            if res.get("max_bytes_hint") != desired_hint:
                res["max_bytes_hint"] = desired_hint
                changed = True

        if changed:
            if not check:
                payload = json.dumps(access, indent=2, ensure_ascii=False) + "\n"
                access_file.write_text(payload, encoding="utf-8", newline="\n")
            updated.append(access_file.relative_to(repo_root).as_posix())

    return updated


def sync_bundle(
    repo_root: Path,
    bundle_dir: str | Path = DEFAULT_BUNDLE_DIR,
    repo_slug: str = DEFAULT_REPO_SLUG,
    check: bool = False,
    now_iso: str | None = None,
) -> dict[str, Any]:
    """Deterministically synchronize ODKN bundle metadata with current repository data."""
    repo_root = Path(repo_root).resolve()
    bundle_path = Path(bundle_dir)
    bundle_root = bundle_path.resolve() if bundle_path.is_absolute() else (repo_root / bundle_path).resolve()

    timestamp = now_iso or utc_now_iso()
    updated_files: list[str] = []
    virtual_bytes: dict[Path, bytes] = {}

    if not bundle_root.is_dir():
        raise FileNotFoundError(f"ODKN bundle directory not found: {bundle_root}")

    resolved = resolve_latest_resources(repo_root)

    # 1. Update datasets/datapackage.yaml first so subsequent sha256 lookups reflect it.
    datapackage_path = bundle_root / "datasets" / "datapackage.yaml"
    dp_changed, dp_bytes = _sync_datapackage_yaml(
        datapackage_path,
        repo_root=repo_root,
        resolved=resolved,
        repo_slug=repo_slug,
        check=check,
    )
    if dp_changed:
        updated_files.append(datapackage_path.relative_to(repo_root).as_posix())
        if dp_bytes is not None:
            virtual_bytes[datapackage_path.resolve()] = dp_bytes

    # 2. Recalculate local path hashes in classifications/*.md.
    cls_dir = bundle_root / "classifications"
    if cls_dir.is_dir():
        for md_file in sorted(cls_dir.glob("*.md")):
            if md_file.name == "index.md":
                continue

            def _upd_cls(fm: dict[str, Any]) -> bool:
                return _update_contract_hashes(fm, bundle_root, virtual_bytes)

            if _replace_yaml_frontmatter(md_file, _upd_cls, check=check):
                updated_files.append(md_file.relative_to(repo_root).as_posix())

    # 3. Synchronize datasets/*.md (local contract hashes, latest CSV refs/hashes/sizes, temporal coverage).
    ds_dir = bundle_root / "datasets"
    if ds_dir.is_dir():
        for md_file in sorted(ds_dir.glob("*.md")):
            if md_file.name == "index.md":
                continue

            spec = DATASET_SPECS.get(md_file.name)
            bounds = scan_temporal_bounds(repo_root, spec["temporal"]) if spec else None

            def _upd_dataset(
                fm: dict[str, Any],
                _spec: dict[str, Any] | None = spec,
                _bounds: tuple[str, str] | None = bounds,
            ) -> bool:
                changed = _update_contract_hashes(fm, bundle_root, virtual_bytes)
                x_odkn = fm.setdefault("x-odkn", {})

                if _spec:
                    for dist in x_odkn.get("distributions") or []:
                        ref = str(dist.get("ref") or "")
                        if not ref:
                            continue
                        for pattern, res_key in _spec["distributions"]:
                            if pattern.search(ref) and res_key in resolved:
                                local_file = resolved[res_key]
                                relpath = local_file.relative_to(repo_root).as_posix()
                                desired_url = raw_github_url(repo_slug, relpath)
                                digest = sha256_file(local_file)
                                size = local_file.stat().st_size

                                if dist.get("ref") != desired_url:
                                    dist["ref"] = desired_url
                                    changed = True
                                if dist.get("sha256") != digest:
                                    dist["sha256"] = digest
                                    changed = True
                                if dist.get("byte_size") != size:
                                    dist["byte_size"] = size
                                    changed = True
                                break

                    if _bounds is not None:
                        start_date, end_date = _bounds
                        cov = x_odkn.setdefault("coverage", {}).setdefault("temporal", {})
                        current_start = _as_date_str(cov.get("start"))
                        current_end = _as_date_str(cov.get("end"))
                        if current_start != start_date:
                            cov["start"] = start_date
                            changed = True
                        if current_end != end_date:
                            cov["end"] = end_date
                            changed = True

                if changed:
                    existing_gen = fm.get("generated")
                    gen_by = (
                        existing_gen.get("by")
                        if isinstance(existing_gen, dict) and existing_gen.get("by")
                        else DEFAULT_GENERATED_BY
                    )
                    fm["generated"] = {"by": str(gen_by), "at": timestamp}

                return changed

            if _replace_yaml_frontmatter(md_file, _upd_dataset, check=check):
                updated_files.append(md_file.relative_to(repo_root).as_posix())

    # 4. Synchronize .odkn/access/datasets/*.access.json.
    updated_files.extend(
        _sync_access_sidecars(
            bundle_root=bundle_root,
            repo_root=repo_root,
            resolved=resolved,
            repo_slug=repo_slug,
            check=check,
        )
    )

    return {
        "synced_at": timestamp,
        "bundle_dir": bundle_root.relative_to(repo_root).as_posix()
        if bundle_root.is_relative_to(repo_root)
        else str(bundle_root),
        "repo_slug": repo_slug,
        "check": check,
        "updated_files": updated_files,
    }


def build_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Deterministically synchronize ODKN bundle metadata in knowledge/."
    )
    parser.add_argument(
        "--repo-slug",
        default=DEFAULT_REPO_SLUG,
        help=f"GitHub repository slug for raw distribution URLs (default: {DEFAULT_REPO_SLUG})",
    )
    parser.add_argument(
        "--bundle-dir",
        default=DEFAULT_BUNDLE_DIR,
        help=f"Path to the ODKN bundle directory (default: {DEFAULT_BUNDLE_DIR})",
    )
    parser.add_argument(
        "--repo-root",
        type=Path,
        default=Path(__file__).resolve().parent.parent,
        help="Repository root directory (default: parent of update/)",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Verify whether any ODKN metadata file is out of sync without modifying files.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_arg_parser()
    args = parser.parse_args(argv)

    result = sync_bundle(
        repo_root=args.repo_root,
        bundle_dir=args.bundle_dir,
        repo_slug=args.repo_slug,
        check=args.check,
    )
    updated = result["updated_files"]

    if args.check:
        if updated:
            print("[!] ODKN bundle out of sync; files needing update:")
            for path in updated:
                print(f"  - {path}")
            return 1
        print("[*] ODKN bundle is in sync.")
        return 0

    if updated:
        print(f"[*] Updated {len(updated)} ODKN metadata file(s):")
        for path in updated:
            print(f"  - {path}")
    else:
        print("[*] ODKN metadata already up to date.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
