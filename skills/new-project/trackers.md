# /new-project — tracker recipes

> Sibling of `SKILL.md`. **Load when:** Phase 4b fills the Operations
> table of `project/issue-tracker.md`. Copy the rows for the chosen
> tracker; replace `<owner/repo>` and the other placeholders.

## Pick the tracker

| Signal | Tracker |
|---|---|
| `git remote get-url origin` is on github.com | GitHub |
| the remote is on a GitLab host | GitLab |
| your human partner names Jira, Linear or another tool | Described |
| no remote, and no tool named | Local markdown |

State the pick and the signal; your human partner confirms or names
another.

## GitHub (`gh`)

| Operation | How |
|---|---|
| Create labels and milestones (once) | `gh label create <name> --description "<meaning>" --force` per label (`--force` updates a label that exists, such as `bug`); `gh api repos/<owner/repo>/milestones -f title="<phase>"` per roadmap phase |
| Publish a roadmap row | `gh issue create --title "<row outcome>" --label <type>,<ready or blocked> --milestone "<phase>" --body "<row text; FRs; Depends on #N>"` |
| Link a row to its feature | `gh api repos/<owner/repo>/issues/<parent>/sub_issues -F sub_issue_id=<id>`; `<id>` is the row issue's numeric `id`, from `gh api repos/<owner/repo>/issues/<N> --jq .id`, not its number |
| List ready work | `gh issue list --label ready` |
| Start a row | `gh issue edit <N> --add-assignee @me --add-label in-progress --remove-label ready` |
| Post the Deviations list at review | `gh issue comment <N> --body-file <file>` |
| Close a row | `Closes #<N>` in the PR body; on merge, `gh issue edit <M> --add-label ready --remove-label blocked` for each row it unblocks |
| Close a gate | `gh issue close <N> --comment "Go/no-go: <link to note>"`; then the same `gh issue edit` for each issue in the next milestone |
| List issues needing triage | `gh issue list --search "no:label"` and `gh issue list --label needs-triage,needs-info` |
| Create an issue | `gh issue create --title "<title>" --body-file <file> --assignee <login>` |
| Comment on an issue | `gh issue comment <N> --body-file <file>` |
| Add or remove a label | `gh issue edit <N> --add-label <a> --remove-label <b>` |
| Close as wontfix | `gh issue edit <N> --add-label wontfix` then `gh issue close <N> --reason "not planned" --comment "<why>"` |
| Create a map | `gh issue create --title "<effort>" --label wayfinding:map --body-file <map body>` |
| Add a ticket to a map | `gh issue create --title "<question>" --label wayfinding:<type> --body-file <file>`, then link it as a sub-issue of the map, as in "Link a row to its feature" |
| Block a ticket | `gh api -X POST repos/<owner/repo>/issues/<N>/dependencies/blocked_by -F issue_id=<id>`; `<id>` is the blocker's numeric `id`, not its number. Without dependencies: a `Blocked by: #<M>` line at the top of the body |
| List a map's frontier | `gh api "repos/<owner/repo>/issues/<map>/sub_issues?per_page=100" --jq 'map(select(.state=="open" and .assignees==[]))[].number'`, then keep each ticket for which `gh api repos/<owner/repo>/issues/<N>/dependencies/blocked_by --jq 'map(select(.state=="open")) == []'` prints `true`; lowest number first |
| Claim a ticket | `gh issue edit <N> --add-assignee @me` and `gh issue comment <N> --body "claimed <date and time>"`, the session's first writes |
| Resolve a ticket | `gh issue comment <N> --body-file <gist and commit link>`, `gh issue close <N>`, then `gh issue edit <map> --body-file <map body with the new line>` |

## GitLab (`glab`)

| Operation | How |
|---|---|
| Create labels and milestones (once) | `glab label create --name <name> --description "<meaning>"`, skipping labels that exist; `glab api projects/:id/milestones -f title="<phase>"` |
| Publish a roadmap row | `glab issue create --title "<row outcome>" --label <labels> --milestone "<phase>" --description "<row text>"` |
| Link a row to its feature | a task list of row issues in the parent issue's description (epics need a paid tier) |
| List ready work | `glab issue list --label ready` |
| Start a row | `glab issue update <N> --assignee <you> --label in-progress --unlabel ready` |
| Post the Deviations list at review | `glab issue note <N> -m "<list>"` |
| Close a row | `Closes #<N>` in the merge request description; `glab issue update <M> --label ready --unlabel blocked` for each row it unblocks |
| Close a gate | `glab issue note <N> -m "Go/no-go: <link>"` then `glab issue close <N>` |
| List issues needing triage | `glab issue list --label needs-triage` and `glab issue list --label needs-info` |
| Create an issue | `glab issue create --title "<title>" --description "<text>" --assignee <login>` |
| Comment on an issue | `glab issue note <N> -m "<text>"` |
| Add or remove a label | `glab issue update <N> --label <a> --unlabel <b>` |
| Close as wontfix | `glab issue update <N> --label wontfix`, a note with the reason, then `glab issue close <N>` |
| Create a map | `glab issue create --title "<effort>" --label wayfinding:map --description "<map body>"` |
| Add a ticket to a map | `glab issue create --title "<question>" --label wayfinding:<type> --description "Part of #<map>\n\n<body>" --linked-issues <map> --link-type relates_to` |
| Block a ticket | `glab issue note <N> -m "/blocked_by #<M>"` (Premium); on the free tier, a `Blocked by: #<M>` line at the top of the description |
| List a map's frontier | `glab api projects/:id/issues/<map>/links`: keep open, unassigned issues with a `wayfinding:` label, then drop each with an open blocker |
| Claim a ticket | `glab issue update <N> --assignee @me` and `glab issue note <N> -m "claimed <date and time>"`, the session's first writes |
| Resolve a ticket | `glab issue note <N> -m "<gist and commit link>"`, `glab issue close <N>`, then `glab issue update <map> --description "<map body with the new line>"` |

## Described (Jira, Linear, other)

Ask your human partner how each operation is done, and write each answer
as steps in the table: the connector tool, or the clicks a person makes.
Map the labels to the tool's own fields where it has them (issue type,
status, epic), and record that map in the Mapping section.

## Local markdown

Create `project/issues/`. One file per issue,
`project/issues/NNN-<slug>.md`, numbered in creation order:

```markdown
---
id: 7
title: Approve a held item
labels: [task, ready]
milestone: Phase 1
parent: 3
blocked_by: []
---
<row text; FRs; Depends on 5>
```

| Operation | How |
|---|---|
| Create labels and milestones (once) | nothing to create: labels and milestones are front-matter values |
| Publish a roadmap row | write the next numbered file |
| Link a row to its feature | set `parent:` to the feature issue's `id` |
| List ready work | `grep -l "ready" project/issues/*.md` |
| Start a row | change `ready` to `in-progress` in `labels:`; add `assignee: <you>` |
| Post the Deviations list at review | append a `## Review` section with the list |
| Close a row | set `labels:` to `[<type>, closed]` and add the PR or commit link |
| Close a gate | close it with a link to its go/no-go note; move dependents from `blocked` to `ready` |
| List issues needing triage | `grep -lE "needs-triage\|needs-info" project/issues/*.md` |
| Create an issue | write the next numbered file, with `assignee:` |
| Comment on an issue | append a dated `## Comment` section |
| Add or remove a label | edit `labels:` |
| Close as wontfix | set `labels:` to `[<type>, wontfix, closed]` and add the reason |
| Create a map | write the next numbered file with `labels: [wayfinding:map]` and the map body |
| Add a ticket to a map | write the next numbered file with `labels: [wayfinding:<type>]` and `parent:` set to the map's `id` |
| Block a ticket | add the blocker's `id` to `blocked_by:` |
| List a map's frontier | files with the map's `parent:`, not `closed`, no `assignee:`, and every `blocked_by:` file `closed` |
| Claim a ticket | add `assignee: <you>` and a dated `## Claimed` line, and save, before any other work |
| Resolve a ticket | append a dated `## Answer` section with the gist and commit link, add `closed` to `labels:`, then add the line to the map file |
