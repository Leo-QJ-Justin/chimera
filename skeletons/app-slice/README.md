# App slice

One tested vertical slice of an application, for the action "approve a
held item". Copy it as the starting shape for application-shaped code:
business rules in `core/`, one module per use case with the ports it
owns, adapters at the edges, and one composition root.

## Layout

```text
src/app/
├── core/policy.py                    # Item, User, Approval, Decision, can_approve; pure
├── use_cases/ports.py                # ItemStore Protocol, owned by the use case
├── use_cases/approve_held_item.py    # ApproveHeldItem.run and its named errors
├── adapters/database/sqlite_store.py # implements ItemStore on sqlite3
├── adapters/api/routes.py            # parse, call the use case, map the result
└── main.py                           # create_app(store), build_app(): the composition root
tests/
├── conftest.py # the in-memory fake store; SQLite fixtures that seed items and read approvals
├── unit/       # policy and use case, with the fake store
├── contract/   # one case set run against the fake and the SQLite store, plus the SQLite rollback case
└── api/        # the route and its error mapping, on a temporary database
```

## One request

```text
POST /items/{id}/approve  {"version": n}
  → adapters/api/routes.py: approve_item
  → use_cases/approve_held_item.py: ApproveHeldItem.run(id, n, user)
      → ItemStore.load(id)                      (port)
      → core/policy.py: can_approve(item, user)
      → ItemStore.save_approval(item, approval) (port; one transaction,
                                                 only at version n)
  ← saved item, or a named error → HTTP status
```

| Outcome | Status | `detail` |
|---|---|---|
| Approved | 200 | (item body) |
| No such item | 404 | `not_found` |
| Stored version is not `n` | 409 | `version_conflict` |
| Item is not held | 409 | `not_held` |
| User is not an approver | 403 | `not_approver` |
| User submitted the item | 403 | `own_item` |

A new use case gets a sibling module in `use_cases/` and its route in
`adapters/api/`. It gets a port only for a second implementation, a
useful fake or an important test boundary. A new store implementation
gets a sibling module in `adapters/` and joins the `under_test`
fixture's parameters in `tests/contract/`.

The store uses the standard-library `sqlite3`, because the slice needs no ORM; a project
that needs migrations adds one inside its own adapter, behind the same port. It has only the
port's methods plus `create_schema`. Items enter
through another use case in a full application. The tests seed items and
read approvals back through fixtures in `tests/conftest.py`, never through
methods on the production adapter.

## Run

```bash
uv sync
uv run pytest
uv run --with uvicorn uvicorn --factory app.main:build_app   # APP_DB_PATH, default app.db
```

## Adopt

1. Copy `src/app/` to `src/<package>/` and copy `tests/` beside it.
   Imports inside the package are relative, so the package code needs no
   edit. Change `app.` in the tests and `packages` in `pyproject.toml`.
2. Replace `user_from_headers` with the project's authentication
   adapter. The slice trusts headers only because it has no identity
   provider.
3. Record each use case in the system design's `## Use cases` table.
