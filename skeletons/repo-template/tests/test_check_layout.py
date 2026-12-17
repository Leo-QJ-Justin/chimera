"""Tests for scripts/check_layout.py: the folder layout is a closed set."""

import importlib.util
import subprocess
from pathlib import Path

import pytest

_SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "check_layout.py"
_spec = importlib.util.spec_from_file_location("check_layout", _SCRIPT)
check_layout = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(check_layout)
check = check_layout.check

CORE_PATHS = [
    "AGENTS.md",
    "CLAUDE.md",
    "README.md",
    "pyproject.toml",
    ".gitignore",
    ".claude/settings.json",
    "project/STATUS.md",
    "project/specs/2026-12-12-login.md",
    "src/app/__init__.py",
    "tests/test_app.py",
    "scripts/check_layout.py",
]


def test_core_layout_passes_with_no_modules():
    assert check(CORE_PATHS, modules=[]) == []


def test_unknown_top_level_folder_fails_and_names_it():
    errors = check([*CORE_PATHS, "misc/notes.txt"], modules=[])
    assert len(errors) == 1
    assert "misc/" in errors[0]


@pytest.mark.parametrize(
    ("folder", "hint"),
    [
        ("reports", "project/findings/"),
        ("journal", "project/findings/"),
        ("research", "project/research/"),
        ("knowledge", "project/research/"),
        ("eval_output", "outputs/"),
        ("logs", "outputs/"),
        ("inputs", "data/raw/"),
    ],
)
def test_known_drift_folders_point_to_their_bucket(folder, hint):
    errors = check([*CORE_PATHS, f"{folder}/x.md"], modules=[])
    assert len(errors) == 1
    assert hint in errors[0]


def test_module_folder_fails_until_module_enabled():
    paths = [*CORE_PATHS, "data/raw/.gitkeep", "evals/dev/cases.json"]
    assert len(check(paths, modules=[])) == 2
    assert check(paths, modules=["ml"]) == []


def test_notebooks_are_core_and_need_no_module():
    paths = [*CORE_PATHS, "notebooks/01-process-sign-in.ipynb"]
    assert check(paths, modules=[]) == []


def test_unknown_module_name_fails_loudly_listing_valid_names():
    with pytest.raises(ValueError, match="sphinx"):
        check(CORE_PATHS, modules=["mll"])


def test_docs_needs_the_sphinx_module():
    errors = check([*CORE_PATHS, "docs/index.md"], modules=[])
    assert len(errors) == 1
    assert "sphinx" in errors[0]


@pytest.mark.parametrize(
    "record",
    [
        "docs/adr/0001-x.md",
        "docs/specs/a.md",
        "docs/findings/b.md",
        "docs/STATUS.md",
        "docs/research/c.md",
        "docs/issues/0001-d.md",
        "docs/out-of-scope/e.md",
    ],
)
def test_records_inside_docs_fail_even_with_sphinx(record):
    errors = check([*CORE_PATHS, "docs/conf.py", record], modules=["sphinx"])
    assert len(errors) == 1
    assert "project/" in errors[0]


def test_sphinx_pages_pass():
    paths = [*CORE_PATHS, "docs/conf.py", "docs/index.md", "docs/flow/forecaster.md"]
    assert check(paths, modules=["sphinx"]) == []


def test_stray_markdown_at_root_fails():
    errors = check([*CORE_PATHS, "RESULTS.md"], modules=[])
    assert len(errors) == 1
    assert "RESULTS.md" in errors[0]


def test_hidden_folders_are_not_checked():
    assert check([*CORE_PATHS, ".github/workflows/ci.yml"], modules=[]) == []


def test_each_bad_folder_reported_once():
    errors = check([*CORE_PATHS, "misc/a.txt", "misc/b.txt"], modules=[])
    assert len(errors) == 1


def test_shared_module_folder_names_every_module_that_owns_it():
    errors = check([*CORE_PATHS, "evals/dev/cases.json"], modules=[])
    assert "'agent' or 'ml'" in errors[0]


def test_main_reads_modules_and_lists_untracked_files(tmp_path, monkeypatch, capsys):
    (tmp_path / "pyproject.toml").write_text('[tool.check_layout]\nmodules = ["ml"]\n')
    for folder in ("src", "data", "scratch"):
        (tmp_path / folder).mkdir()
        (tmp_path / folder / "file.txt").write_text("x")
    subprocess.run(["git", "init", "-q"], cwd=tmp_path, check=True)
    subprocess.run(["git", "add", "pyproject.toml", "src"], cwd=tmp_path, check=True)
    monkeypatch.chdir(tmp_path)

    assert check_layout.main() == 1
    errors = capsys.readouterr().err.splitlines()
    assert len(errors) == 1
    assert errors[0].startswith("scratch/: not a layout folder")
