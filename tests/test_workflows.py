from pathlib import Path
import yaml


ROOT_DIR = Path(__file__).resolve().parent.parent
WORKFLOWS_DIR = ROOT_DIR / ".github" / "workflows"


def _load_workflow(filename: str):
    path = WORKFLOWS_DIR / filename
    raw = path.read_text(encoding="utf-8")
    parsed = yaml.safe_load(raw)
    # PyYAML 1.1 parses bare `on:` key as boolean True
    triggers = parsed.get("on") if "on" in parsed else parsed.get(True)
    return raw, parsed, triggers


def test_update_workflow_independent_flows_and_publish():
    raw, wf, triggers = _load_workflow("update-anh-saldos.yml")

    # No deprecated ::set-output or hardcoded upstream push URL
    assert "::set-output" not in raw
    assert "sociedatos/bo-combustible.git" not in raw
    assert "lfs: true" not in raw

    # Schedule & manual dispatch
    assert {"cron": "17 * * * *"} in triggers["schedule"]
    dispatch_inputs = triggers["workflow_dispatch"]["inputs"]
    assert "flows" in dispatch_inputs
    assert dispatch_inputs["flows"]["default"] == "all"

    assert wf["permissions"]["contents"] == "read"
    assert wf["concurrency"]["group"] == "update-anh-saldos"
    assert wf["concurrency"]["cancel-in-progress"] is False

    # Extract job: parallel matrix with fail-fast: false and all 3 flows (inherits contents: read)
    extract = wf["jobs"]["extract"]
    assert "permissions" not in extract or extract["permissions"].get("contents") == "read"
    assert extract["strategy"]["fail-fast"] is False
    matrix_include = extract["strategy"]["matrix"]["include"]
    flows = {entry["flow"]: entry["command"] for entry in matrix_include}
    assert set(flows.keys()) == {"anh-discrete", "anh-abastecimiento", "ypfb"}
    assert "update/update.py" in flows["anh-discrete"]
    assert "update/update_abastecimiento.py --update-stations" in flows["anh-abastecimiento"]
    assert "update/update_ypfb.py" in flows["ypfb"]

    extract_runs = "\n".join(step.get("run", "") for step in extract["steps"])
    assert "tr '[:upper:]' '[:lower:]'" in extract_runs
    assert "grep -Fq" in extract_runs

    extract_uses = [step.get("uses", "") for step in extract["steps"]]
    assert "actions/checkout@v4" in extract_uses
    assert "actions/setup-python@v5" in extract_uses
    assert "actions/upload-artifact@v4" in extract_uses

    # Publish job: runs always() after extract with contents: write, syncs ODKN, commits safely
    publish = wf["jobs"]["publish"]
    assert publish["needs"] == "extract"
    assert publish["if"] == "always()"
    assert publish["permissions"]["contents"] == "write"

    publish_uses = [step.get("uses", "") for step in publish["steps"]]
    assert "actions/checkout@v4" in publish_uses
    assert "actions/download-artifact@v4" in publish_uses

    publish_runs = "\n".join(step.get("run", "") for step in publish["steps"])
    assert "python update/sync_odkn.py" in publish_runs
    assert "GITHUB_STEP_SUMMARY" in publish_runs
    assert "git diff --cached --quiet" in publish_runs
    assert "git reset HEAD -- knowledge" in publish_runs
    assert "git rebase origin/main" in publish_runs
    assert '[ "$attempt" -eq 3 ]' in publish_runs


def test_validate_odkn_workflow_structure():
    raw, wf, triggers = _load_workflow("validate-odkn.yml")

    assert "main" in triggers["push"]["branches"]
    assert "main" in triggers["pull_request"]["branches"]
    assert "workflow_dispatch" in triggers
    assert wf["permissions"]["contents"] == "read"

    jobs = wf["jobs"]
    assert len(jobs) >= 1
    all_runs = "\n".join(
        step.get("run", "")
        for job in jobs.values()
        for step in job.get("steps", [])
    )
    assert "pytest -v" in all_runs
    assert "python update/sync_odkn.py --check" in all_runs
    assert "validate.py --strict knowledge" in all_runs
    assert "odkn validate knowledge --check-crosswalk --strict --json" in all_runs
    assert "odkn check-crosswalk knowledge --strict --json" in all_runs
    assert "odkn schema-index knowledge --check" in all_runs
    assert "odkn verify knowledge --all --min-trust discovery --json" in all_runs
