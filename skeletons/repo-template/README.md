# {{PROJECT_NAME}}

{{One paragraph for a human reader.}}

## Quick start

```bash
uv sync
uv run pre-commit install --hook-type pre-commit --hook-type pre-push
uv run pytest
```

Current state and run commands: [project/STATUS.md](project/STATUS.md).

## Application code

If this repo enables the `web` module, start the application package
from chimera's `skeletons/app-slice/`: business rules in `core/`, use
cases with the ports they own, adapters at the edges, and one
composition root.
