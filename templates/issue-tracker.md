# Issue tracker

> Project record, written by `/new-project`. Chimera skills name an
> operation ("publish the row"); this file says how this repository
> does it. Change it here, and every skill follows.

## Tracker

- **Kind:** {{GitHub | GitLab | described (Jira, Linear, other) | local markdown}}
- **Where:** {{owner/repo, project URL, or `project/issues/`}}
- **Access:** {{the CLI or connector the agent uses, e.g. `gh`, `glab`,
  the Jira connector; or "files only"}}

## Labels

| Label | Meaning | Set by |
|---|---|---|
| `task` | A build-mode row: it delivers behavior. | Publish a roadmap row, `/triage` |
| `spike` | An exploration-mode row: it answers a question. | Publish a roadmap row, `/triage` |
| `bug` | A defect found after merge. | whoever files it, or `/triage` |
| `gate` | A gate row: a go/no-go note decides the next milestone. | Publish a roadmap row |
| `ready` | Its dependencies are done; anyone may start it. | Publish a roadmap row, Close a row, Close a gate, `/triage` |
| `ready-for-agent` | Its task spec or row note is approved, so subagent execution may run it unattended. | your human partner |
| `in-progress` | A branch exists for it. | Start a row |
| `blocked` | It waits on another issue, named in its body. | Publish a roadmap row |
| `needs-triage` | Filed from outside the loop; not yet evaluated. | `/triage` |
| `needs-info` | Waits on the reporter; the triage notes say for what. | `/triage` |
| `wontfix` | Closed without work; the comment says why. | `/triage` |
| `wayfinding:map` | A wayfinding map: the index of one foggy effort's decisions. | `/wayfinding` |
| `wayfinding:<type>` | A decision ticket on a map: `research`, `grilling`, `prototype` or `legwork`. Never carries row labels. | `/wayfinding` |

Chimera's own words stay inside the loop: build mode is `task`,
exploration mode is `spike`. A personal GitHub repository has no issue
types, so these are labels everywhere.

## Mapping

| Chimera | Tracker |
|---|---|
| Roadmap row | One issue |
| Roadmap phase | Milestone |
| Feature (feature spec over several rows) | Parent issue; its rows are sub-issues |
| Gate row | `gate` issue; the next milestone's issues are `blocked` by it |
| Wayfinding map | `wayfinding:map` issue; its decision tickets are child issues |
| Sprint | None: the roadmap is a queue |

## Operations

| Operation | How, in this repository |
|---|---|
| Create labels and milestones (once) | {{command or steps}} |
| Publish a roadmap row | {{command or steps}} |
| Link a row to its feature | {{command or steps}} |
| List ready work | {{command or steps}} |
| Start a row | {{command or steps}} |
| Post the Deviations list at review | {{command or steps}} |
| Close a row | {{command or steps}} |
| Close a gate | {{command or steps, with a link to its go/no-go note}} |
| List issues needing triage | {{command or steps}} |
| Create an issue | {{command or steps}} |
| Comment on an issue | {{command or steps}} |
| Add or remove a label | {{command or steps}} |
| Close as wontfix | {{command or steps}} |
| Create a map | {{command or steps}} |
| Add a ticket to a map | {{command or steps}} |
| Block a ticket | {{command or steps}} |
| List a map's frontier | {{command or steps}} |
| Claim a ticket | {{command or steps}} |
| Resolve a ticket | {{command or steps}} |
