"""Fail when a file sits outside the repo's declared layout.

Every folder has one lifecycle (see AGENTS.md, "Where things go"). The set
of top-level folders is closed: core folders, plus the folders of each
module enabled in pyproject.toml under [tool.check_layout]. Anything else
fails with a pointer to the folder it most likely belongs in.

Checks tracked and untracked-but-not-ignored files, so gitignored folders
(plans/, outputs/, .venv/) never trip it.

    uv run python scripts/check_layout.py
"""

import subprocess
import sys
import tomllib
from pathlib import Path

CORE_FOLDERS = {"project", "src", "tests", "scripts", "notebooks", "plans", "outputs"}

MODULE_FOLDERS = {
    "agent": {"context", "evals"},
    "ml": {"data", "evals"},
    "web": {"frontend"},
    "deploy": {"infra"},
    "sphinx": {"docs"},
}

ROOT_MARKDOWN = {
    "AGENTS.md",
    "CLAUDE.md",
    "README.md",
    "CHANGELOG.md",
    "CONTRIBUTING.md",
}

# Folder names that keep reappearing, and the bucket each one belongs in.
DRIFT_HINTS = {
    "reports": "project/findings/",
    "research": "project/research/",
    "studies": "project/findings/",
    "journal": "project/findings/",
    "knowledge": "project/research/, or context/ if the product agent reads it at runtime",
    "eval_output": "outputs/ (gitignored)",
    "results": "outputs/ (gitignored)",
    "logs": "outputs/ (gitignored)",
    "artifacts": "outputs/ (gitignored)",
    "out": "outputs/ (gitignored)",
    "inputs": "data/raw/",
    "raw": "data/raw/",
}

# Project records: they live in project/, never in the published Sphinx site.
RECORD_NAMES = {
    "specs",
    "adr",
    "findings",
    "research",
    "issues",
    "out-of-scope",
    "plans",
    "STATUS.md",
    "roadmap.md",
}


def check(paths: list[str], modules: list[str]) -> list[str]:
    """Return one error per misplaced path; an empty list means the layout passes.

    Args:
        paths: repo-relative file paths, as git lists them.
        modules: enabled module names from `[tool.check_layout] modules`.

    Raises:
        ValueError: a module name is unknown; the message lists the valid names.
    """
    unknown = set(modules) - MODULE_FOLDERS.keys()
    if unknown:
        raise ValueError(
            f"unknown module(s) {sorted(unknown)}; valid: {sorted(MODULE_FOLDERS)}"
        )
    allowed = CORE_FOLDERS.union(*(MODULE_FOLDERS[m] for m in modules))
    modules_of: dict[str, list[str]] = {}
    for module, folders in sorted(MODULE_FOLDERS.items()):
        for folder in folders:
            modules_of.setdefault(folder, []).append(module)

    errors: list[str] = []
    reported: set[str] = set()
    for path in sorted(paths):
        parts = Path(path).parts
        top = parts[0]
        if top.startswith("."):
            continue

        if len(parts) == 1:
            if top.endswith(".md") and top not in ROOT_MARKDOWN:
                errors.append(
                    f"{top}: stray markdown at the root; records go in project/"
                )
            continue

        if top not in allowed:
            if top in reported:
                continue
            reported.add(top)
            if top in modules_of:
                names = " or ".join(f"'{m}'" for m in modules_of[top])
                errors.append(
                    f"{top}/: belongs to the {names} module; enable it in "
                    "[tool.check_layout] modules or move the files"
                )
            elif top in DRIFT_HINTS:
                errors.append(
                    f"{top}/: not a layout folder; move to {DRIFT_HINTS[top]}"
                )
            else:
                errors.append(
                    f"{top}/: not a layout folder; place it in an existing folder "
                    "by lifecycle (AGENTS.md), or ask before adding a new one"
                )
            continue

        if top == "docs":
            record = next((p for p in parts[1:] if p in RECORD_NAMES), None)
            if record:
                errors.append(
                    f"{path}: '{record}' is a project record; move to project/"
                )

    return errors


def main() -> int:
    """Check every tracked and untracked, not ignored, file; return the exit code."""
    root = Path(
        subprocess.run(
            ["git", "rev-parse", "--show-toplevel"],
            capture_output=True,
            text=True,
            check=True,
        ).stdout.strip()
    )
    config = tomllib.loads((root / "pyproject.toml").read_text())
    modules = config.get("tool", {}).get("check_layout", {}).get("modules", [])
    listed = subprocess.run(
        ["git", "ls-files", "--cached", "--others", "--exclude-standard"],
        capture_output=True,
        text=True,
        check=True,
        cwd=root,
    ).stdout.splitlines()

    errors = check(listed, modules)
    for error in errors:
        print(error, file=sys.stderr)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
