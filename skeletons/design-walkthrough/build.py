# /// script
# requires-python = ">=3.11"
# dependencies = ["pyyaml"]
# ///
"""Check system-map.yaml and build system-map.html from it.

The map is the one home for parts, connections, walkthroughs and findings.
page.html draws the tabs every project shares and holds no project content;
a project adds its own drawings under `tabs`. Any error stops the build,
because a page with a missing step looks complete. The checks cover
references and dead ends, never whether a rule is the right one.

Run: uv run project/walkthroughs/build.py [folder] [--steps] [--done]
"""

import argparse
import base64
import json
import mimetypes
import re
import sys
from pathlib import Path

import yaml

STATUSES = {"given", "decided", "proposed", "open", "future"}
KINDS = {"person", "part", "store", "external"}
FINDING_STATUSES = {"fixed", "asked", "answered", "for-users"}
VIEWS = {"map", "mockup", "actors"}

# Allowed keys per element; True marks a required one. A misspelled key is an
# error because the page would otherwise drop the value without a sign.
SHAPES: dict[str, dict[str, bool]] = {
    "map": {"title": True, "example": False, "rules": False, "tabs": False, "results": False, "lanes": False,
            "bands": False, "records": False, "states": False, "actors": False, "parts": True, "connections": True,
            "decisions": False, "walkthroughs": True, "findings": False},
    "tab": {"name": True, "file": True},
    "lane": {"id": True, "label": True, "cols": True},
    "band": {"row": True, "label": True},
    "record": {"title": True, "fields": True},
    "field": {"name": True, "means": True},
    "states": {"field": True, "values": True},
    "state": {"name": True, "means": True},
    "actor": {"state": True, "who": True, "note": True},
    "part": {"id": True, "name": True, "cell": True, "kind": False, "status": False, "does": True, "starts": False,
             "notes": False, "code": False},
    "connection": {"id": True, "from": True, "to": True, "carries": True, "status": False},
    "decision": {"id": True, "question": True, "affects": True, "options": True, "drawn": True, "waits_on": False,
                 "record": False, "decided": False},
    "option": {"name": True, "effect": True},
    "walkthrough": {"id": True, "title": True, "status": False, "record": False, "from": False, "answer": False, "steps": True,
                    "rejoin": False, "end": False, "expect": False},
    "step": {"id": False, "at": True, "text": True, "when": False, "rule": False, "reads": False, "sets": False,
             "asks": False, "answer": False, "user": False, "data": False},
    "user": {"who": True, "sees": True, "can": True, "if_nothing": True, "screen": False},
    "data": {"note": True, "before": False, "after": False, "picture": False},
    "finding": {"id": True, "seen_in": True, "flaw": True, "status": True, "basis": False,
                "change": False, "recommend": False, "answer": False, "touched": True},
}
LISTS = {"tabs": "tab", "actors": "actor", "lanes": "lane", "bands": "band", "parts": "part", "connections": "connection", "decisions": "decision",
         "walkthroughs": "walkthrough", "findings": "finding"}


def silent_changes(text: str) -> list[str]:
    """Return one message per line where YAML would cut or change a plain value."""
    found = []
    for n, line in enumerate(text.splitlines(), 1):
        if line.lstrip().startswith("#"):
            continue
        bare = re.sub(r"""(^|[:\[{,-]\s*)("(?:[^"\\]|\\.)*"|'(?:[^']|'')*')""", r"\1''", line)
        # A comment after a bare key, as in `parts: # the boxes`, cuts nothing.
        if re.search(r"\S\s+#", bare) and not re.match(r"\s*[\w-]+:\s+#", bare):
            found.append(f"line {n}: ' #' starts a comment and cuts the value short; quote the value")
        if word := re.search(r":\s+(yes|no|on|off)\s*$", bare, re.IGNORECASE):
            found.append(f"line {n}: a bare {word.group(1)} becomes true or false; quote the value")
    return found


def shape_errors(m: object) -> list[str]:
    """Return one message per unknown key, missing key or empty value."""
    errors: list[str] = []

    def test(x: object, kind: str, where: str) -> bool:
        if not isinstance(x, dict):
            errors.append(f"{where}: expected keys and values, got {x!r}")
            return False
        shape = SHAPES[kind]
        errors.extend(f"{where}: unknown key {k!r}; allowed: {sorted(shape)}" for k in x if k not in shape)
        errors.extend(f"{where}: missing {k!r}" for k, required in shape.items() if required and k not in x)
        errors.extend(f"{where}: {k!r} is empty; quote a value that holds a comma or colon"
                      for k, v in x.items() if v is None)
        return True

    if not test(m, "map", "system-map.yaml"):
        return errors
    for key, kind in LISTS.items():
        for i, x in enumerate(m.get(key) or []):
            where = f"{key}[{i}]"
            if not test(x, kind, where):
                continue
            where = f"{kind} {x.get('id', i)}"
            for option in x.get("options") or [] if kind == "decision" else []:
                test(option, "option", f"{where} option")
            for n, step in enumerate(x.get("steps") or [], 1) if kind == "walkthrough" else []:
                if test(step, "step", f"{where} step {n}"):
                    for part in ("user", "data"):
                        if part in step:
                            test(step[part], part, f"{where} step {n} {part}")
    if "states" in m and test(m["states"], "states", "states"):
        for value in m["states"].get("values") or []:
            test(value, "state", "state")
    for rid, record in (m.get("records") or {}).items():
        if test(record, "record", f"record {rid}"):
            for field in record.get("fields") or []:
                test(field, "field", f"record {rid} field")
    return errors


def with_defaults(m: dict) -> dict:
    """Return the map with every optional part filled in, so that a short map needs only what it uses.

    A part or connection without a status is `proposed`, because nobody has agreed to it yet.
    """
    parts = [{"kind": "part", "status": "proposed", **p} for p in m["parts"]]
    columns = max((p["cell"][0] for p in parts), default=0)
    rows = sorted({p["cell"][1] for p in parts})
    return {"tabs": [], "decisions": [], "findings": [],
            "lanes": [{"id": "all", "label": "", "cols": [0, columns]}],
            "bands": [{"row": row, "label": ""} for row in rows],
            **m, "parts": parts, "connections": [{"status": "proposed", **c} for c in m["connections"]]}


def anchor_index(steps: list[dict], anchor: str) -> int | None:
    """Return the position of the step with this id, or None."""
    return next((i for i, s in enumerate(steps) if s.get("id") == anchor), None)


def resolve(m: dict) -> tuple[dict[str, dict], list[str]]:
    """Give each walkthrough its full step list, with the steps it shares with its parent.

    Returns:
        The resolved walkthroughs by id, and one message per broken `from` or `rejoin`.
    """
    walks = {w["id"]: w for w in m["walkthroughs"]}
    routes: dict[str, dict] = {}
    errors: list[str] = []

    def build(wid: str, above: tuple[str, ...]) -> dict | None:
        if wid in routes:
            return routes[wid]
        w = walks[wid]
        prefix: list[dict] = []
        parent = None
        record = w.get("record")
        if "from" in w:
            pid, _, anchor = str(w["from"]).partition("#")
            if pid in above + (wid,) or pid not in walks:
                errors.append(f"walkthrough {wid}: from {w['from']!r} names a missing walkthrough or a cycle")
                return None
            base = build(pid, above + (wid,))
            if base is None:
                return None
            index = anchor_index(base["steps"], anchor)
            if index is None:
                errors.append(f"walkthrough {wid}: from {w['from']!r} names a step id that {pid} does not have")
                return None
            prefix = [{**s, "shared": True} for s in base["steps"][: index + 1]]
            parent = {"id": pid, "index": index}
            record = base["record"]
        steps = prefix + [{**s, "shared": False} for s in w["steps"]]
        state: dict = {}
        for s in steps:
            state = {**state, **s.get("sets", {})}
            s["state"] = state
        routes[wid] = {"id": wid, "title": w["title"], "status": w.get("status"), "record": record, "answer": w.get("answer"),
                       "end": w.get("end"), "expect": w.get("expect"), "steps": steps, "parent": parent, "branches": [], "rejoin": None}
        return routes[wid]

    for wid in walks:
        build(wid, ())
    for wid, r in routes.items():
        if r["parent"]:
            routes[r["parent"]["id"]]["branches"].append(
                {"id": wid, "index": r["parent"]["index"], "answer": r["answer"]})
        if target := walks[wid].get("rejoin"):
            tid, _, anchor = str(target).partition("#")
            index = anchor_index(routes[tid]["steps"], anchor) if tid in routes else None
            if index is None:
                errors.append(f"walkthrough {wid}: rejoin {target!r} names no step")
            else:
                r["rejoin"] = {"id": tid, "index": index}
    return routes, errors


def structure_errors(m: dict, repo: Path) -> list[str]:
    """Return broken references among lanes, parts, connections, decisions and findings."""
    errors: list[str] = []
    parts = {p["id"]: p for p in m["parts"]}
    ids = [x["id"] for key in ("parts", "connections", "decisions", "walkthroughs", "findings") for x in m[key]]
    errors += [f"id {i!r} is used {ids.count(i)} times" for i in sorted(set(ids)) if ids.count(i) > 1]
    columns = [c for lane in m["lanes"] for c in range(lane["cols"][0], lane["cols"][1] + 1)]
    if columns != list(range(len(columns))):
        errors.append(f"lanes must cover columns 0, 1, 2 and so on once each; got {columns}")
    rows = {b["row"] for b in m["bands"]}
    taken: dict[tuple, str] = {}
    for p in m["parts"]:
        cell = tuple(p["cell"])
        if cell in taken:
            errors.append(f"part {p['id']}: cell {list(cell)} is taken by {taken[cell]}")
        taken[cell] = p["id"]
        if cell[0] not in columns or cell[1] not in rows:
            errors.append(f"part {p['id']}: cell {list(cell)} is outside the lanes or bands")
        if p["kind"] not in KINDS:
            errors.append(f"part {p['id']}: kind {p['kind']!r}; allowed: {sorted(KINDS)}")
        errors += [f"part {p['id']}: code path {path!r} does not exist" for path in p.get("code", [])
                   if not (repo / path).exists()]
    errors += [f"{kind} {x['id']}: status {x.get('status')!r}; allowed: {sorted(STATUSES)}"
               for kind, key in (("part", "parts"), ("connection", "connections"), ("walkthrough", "walkthroughs"))
               for x in m[key] if x.get("status", "decided") not in STATUSES]
    errors += [f"connection {c['id']}: {end} {c[end]!r} is not a part"
               for c in m["connections"] for end in ("from", "to") if c[end] not in parts]
    for d in m["decisions"]:
        errors += [f"decision {d['id']}: affects {a!r}, which is not a part" for a in d["affects"] if a not in parts]
        if d["drawn"] not in {o["name"] for o in d["options"]}:
            errors.append(f"decision {d['id']}: drawn {d['drawn']!r} is not one of its options")
        if not d.get("decided") and "waits_on" not in d:
            errors.append(f"decision {d['id']}: open, so it needs `waits_on`")
    names = {v["name"] for v in m["states"]["values"]} if "states" in m else set()
    for a in m.get("actors", []):
        if a["state"] not in names:
            errors.append(f"actor row {a['state']} / {a['who']}: state is not in states: {sorted(names)}")
        if parts.get(a["who"], {}).get("kind") != "person":
            errors.append(f"actor row {a['state']} / {a['who']}: who is not a person on the map")
    views = VIEWS | {t["name"] for t in m["tabs"]}
    needs = {"fixed": ("basis", "change"), "asked": ("recommend",), "answered": ("answer", "change"), "for-users": ()}
    for f in m["findings"]:
        where = f"finding {f['id']}"
        if f["status"] not in FINDING_STATUSES:
            errors.append(f"{where}: status {f['status']!r}; allowed: {sorted(FINDING_STATUSES)}")
        errors += [f"{where}: status {f['status']!r} needs {k!r}" for k in needs.get(f["status"], ()) if k not in f]
        if f["seen_in"] not in views:
            errors.append(f"{where}: seen_in {f['seen_in']!r}; allowed: {sorted(views)}")
        errors += [f"{where}: touched {t!r} is not an id in the map" for t in f["touched"] if t not in ids]
    return errors


def read_results(m: dict, here: Path) -> tuple[dict, list[str]]:
    """Return what a trial of the steps computed, and one message per missing or incomplete result."""
    if "results" not in m:
        return {}, [f"walkthrough {w['id']}: `expect` needs a `results` file" for w in m["walkthroughs"] if "expect" in w]
    path = here / m["results"]
    if not path.exists():
        return {}, [f"results {m['results']!r} does not exist; run the script that writes it"]
    results = json.loads(path.read_text(encoding="utf-8"))
    found = results.get("walkthroughs", {})
    walks = {w["id"]: w for w in m["walkthroughs"]}
    errors = [f"results: {wid!r} is not a walkthrough" for wid in found if wid not in walks]
    errors += [f"walkthrough {wid}: `expect` has no result with `holds` and `got`" for wid, w in walks.items()
               if "expect" in w and not {"holds", "got"} <= found.get(wid, {}).keys()]
    return results, errors


def screen_names(mockup_text: str) -> set[str]:
    """Return the names of the mockup's screens."""
    return set(re.findall(r'data-screen="([^"]+)"', mockup_text))


def walkthrough_errors(m: dict, routes: dict[str, dict], here: Path) -> list[str]:
    """Return every skipped step, dead end and disagreement between the three perspectives."""
    errors: list[str] = []
    parts = {p["id"]: p for p in m["parts"]}
    conns = {c["id"]: c for c in m["connections"]}
    rules_text = (here / m["rules"]).read_text(encoding="utf-8") if m.get("rules") else ""
    mockup = here / "mockup.html"
    mockup_text = mockup.read_text(encoding="utf-8") if mockup.exists() else ""
    screens = screen_names(mockup_text)

    for wid, r in routes.items():
        records = m.get("records") or {}
        if (records or r["record"]) and r["record"] not in records:
            errors.append(f"walkthrough {wid}: record {r['record']!r} is not in records")
            continue
        fields = {f["name"] for f in records[r["record"]]["fields"]} if records else set()
        if r["parent"] and not r["answer"]:
            errors.append(f"walkthrough {wid}: a branch needs `answer`")
        if bool(r["rejoin"]) == bool(r["end"]):
            errors.append(f"walkthrough {wid}: needs exactly one of `end` and `rejoin`")
        reached: set[str] = set()
        known: set[str] = set()
        for i, s in enumerate(r["steps"]):
            where = f"walkthrough {wid} step {i + 1}"
            c = conns.get(s["at"])
            if c is None and s["at"] not in parts:
                errors.append(f"{where}: at {s['at']!r} is not a part or a connection")
                continue
            here_part = c["from"] if c else s["at"]
            # Stores and outside systems hold content already; a part with `starts` wakes itself.
            wakes = parts[here_part]["kind"] in {"store", "external"} or "starts" in parts[here_part]
            if i and here_part not in reached and not wakes:
                errors.append(f"{where}: {here_part} acts before any step reaches it")
            reached |= {c["from"], c["to"]} if c else {s["at"]}
            errors += [f"{where}: reads {k!r} before any step sets it" for k in s.get("reads", []) if k not in known]
            errors += [f"{where}: sets {k!r}, which is not a field of {r['record']}: {sorted(fields)}"
                       for k in s.get("sets", {}) if k not in fields]
            known |= set(s.get("sets", {}))
            state = s.get("sets", {}).get(m["states"]["field"]) if "states" in m else None
            if state and state not in {v["name"] for v in m["states"]["values"]}:
                errors.append(f"{where}: sets the state {state!r}, which is not in states")
            if s["shared"]:
                continue
            if s.get("rule") and not re.search(rf"(?<![\w-]){re.escape(s['rule'])}(?![\w-])", rules_text):
                errors.append(f"{where}: rule {s['rule']!r} is not in {m.get('rules', 'a rules file (set `rules`)')}")
            branches = [b for b in r["branches"] if b["index"] == i]
            if branches and not (s.get("asks") and s.get("answer")):
                errors.append(f"{where}: {', '.join(b['id'] for b in branches)} branch here, so it needs `asks` and `answer`")
            if s.get("asks") and not branches:
                errors.append(f"{where}: asks a question, but no other walkthrough takes another answer")
            if c and parts[c["to"]]["kind"] == "person" and "user" not in s:
                errors.append(f"{where}: reaches {c['to']}, a person, so it needs `user`")
            if user := s.get("user"):
                if parts.get(user["who"], {}).get("kind") != "person":
                    errors.append(f"{where}: user {user['who']!r} is not a person on the map")
                walked = {s.get("answer")} | {b["answer"] for b in branches}
                if len(user["can"]) > 1:
                    errors += [f"{where}: {user['who']} can {a!r}, but no walkthrough shows what happens next"
                               for a in user["can"] if a not in walked]
                if "screen" in user:
                    if user["screen"] not in screens:
                        errors.append(f"{where}: screen {user['screen']!r} is not in mockup.html: {sorted(screens)}")
                    block = re.search(rf'data-screen="{re.escape(user["screen"])}".*?(?=data-screen="|$)',
                                      mockup_text, re.DOTALL)
                    buttons = set(re.findall(r'data-action="([^"]+)"', block.group(0))) if block else set()
                    if block and buttons != set(user["can"]):
                        errors.append(f"{where}: the map lets {user['who']} do {sorted(user['can'])}, "
                                      f"the mockup screen offers {sorted(buttons)}")
                elif user["can"] and screens:
                    errors.append(f"{where}: {user['who']} acts here, so name the mockup `screen`")
            picture = s.get("data", {}).get("picture")
            if picture and not (here / picture).exists():
                errors.append(f"{where}: picture {picture!r} does not exist")
    return errors


def actor_table(m: dict, routes: dict[str, dict]) -> list[dict]:
    """Return one row per state and person, with what the walkthroughs show there.

    The rows come from every combination, not from the walkthroughs, because
    the gaps are the combinations that no walkthrough thought of.
    """
    if "states" not in m:
        return []
    notes = {(a["state"], a["who"]): a["note"] for a in m.get("actors", [])}
    rows = []
    for state in m["states"]["values"]:
        for person in (p for p in m["parts"] if p["kind"] == "person"):
            views = [{**s["user"], "walk": r["id"], "index": i}
                     for r in routes.values() for i, s in enumerate(r["steps"])
                     if not s["shared"] and s.get("user", {}).get("who") == person["id"]
                     and s["state"].get(m["states"]["field"]) == state["name"]]
            rows.append({"state": state["name"], "who": person["id"], "views": views,
                         "note": notes.get((state["name"], person["id"]))})
    return rows


def open_ends(m: dict, routes: dict[str, dict], screens: set[str], actors: list[dict], results: dict) -> list[str]:
    """Return what the design still leaves unanswered. These are work, not errors."""
    left = []
    walked = {s["at"] for r in routes.values() for s in r["steps"]}
    left += [f"connection {c['id']} is on no walkthrough" for c in m["connections"]
             if c["id"] not in walked and c["status"] != "future"]
    used = {s.get("user", {}).get("screen") for r in routes.values() for s in r["steps"]}
    left += [f"mockup screen {name!r} is on no walkthrough" for name in sorted(screens - used)]
    left += [f"actor table: nobody has said what {a['who']} can do while a case is {a['state']}"
             for a in actors if not a["views"] and not a["note"]]
    left += [f"walkthrough {wid}: expected {r['expect']!r}, the trial gave {results['walkthroughs'][wid]['got']!r}"
             for wid, r in routes.items() if r["expect"] and not results["walkthroughs"][wid]["holds"]]
    left += [f"finding {f['id']} waits for an answer" for f in m["findings"] if f["status"] == "asked"]
    return left


def embed_pictures(routes: dict[str, dict], here: Path) -> None:
    """Replace each picture path with its bytes, so the page is one file that can be sent."""
    for r in routes.values():
        for s in r["steps"]:
            path = s.get("data", {}).get("picture")
            if path and not path.startswith("data:"):
                kind = mimetypes.guess_type(path)[0] or "application/octet-stream"
                payload = base64.b64encode((here / path).read_bytes()).decode()
                s["data"] = {**s["data"], "picture": f"data:{kind};base64,{payload}"}


def repo_root(here: Path) -> Path:
    """Return the nearest folder above that holds .git, else the folder itself."""
    return next((p for p in (here, *here.parents) if (p / ".git").exists()), here)


def steps_text(m: dict, routes: dict[str, dict]) -> str:
    """Return every walkthrough as plain text, to read in one go."""
    lines = []
    for r in routes.values():
        lines.append(f"\n{r['id']} {r['title']}")
        for n, s in enumerate(r["steps"], 1):
            if s["shared"]:
                continue
            values = ", ".join(f"{k}={v}" for k, v in s["state"].items())
            lines.append(f"  {n}. [{s['at']}] {s['text']}  ({values})")
            if user := s.get("user"):
                lines.append(f"     {user['who']} sees: {user['sees']} Can: {', '.join(user['can']) or 'nothing'}. "
                             f"If nothing: {user['if_nothing']}")
        lines.append(f"  ends: {r['end'] or 'continues in ' + r['rejoin']['id']}")
    return "\n".join(lines)


def build(here: Path) -> tuple[str, list[str], str]:
    """Check the map in a folder and return its page, what is left to do and its steps as text.

    Raises:
        ValueError: The map has errors; the message lists every one found.
    """
    text = (here / "system-map.yaml").read_text(encoding="utf-8")
    try:
        m = yaml.safe_load(text)
    except yaml.YAMLError as error:
        raise ValueError(f"system-map.yaml cannot be read; quote text that holds a comma, colon or question mark\n{error}") from error
    errors = silent_changes(text) + shape_errors(m)
    if not errors:
        m = with_defaults(m)
        results, errors = read_results(m, here)
        errors += structure_errors(m, repo_root(here))
        errors += [f"tab {t['name']}: file {t['file']!r} does not exist" for t in m["tabs"] if not (here / t["file"]).exists()]
    if not errors:
        routes, errors = resolve(m)
        errors = errors or walkthrough_errors(m, routes, here)
    if errors:
        raise ValueError("\n".join(errors))
    mockup = here / "mockup.html"
    screens = screen_names(mockup.read_text(encoding="utf-8")) if mockup.exists() else set()
    actors = actor_table(m, routes)
    left = open_ends(m, routes, screens, actors, results)
    embed_pictures(routes, here)
    tabs = [{**t, "html": (here / t["file"]).read_text(encoding="utf-8")} for t in m["tabs"]]
    data = {**m, "routes": routes, "left": left, "actor_table": actors, "results": results, "tabs": tabs,
            "mockup": mockup.read_text(encoding="utf-8") if mockup.exists() else None}
    payload = json.dumps(data, ensure_ascii=False, default=str).replace("<", "\\u003c")
    page = (Path(__file__).resolve().parent / "page.html").read_text(encoding="utf-8")
    # Only the first slot: page.html names the marker again where it fills a project's own tab.
    return page.replace("/*MAP_DATA*/null", payload, 1), left, steps_text(m, routes)


def main() -> None:
    """Write system-map.html; with --done, also fail while something is left to do."""
    parser = argparse.ArgumentParser(description="Check system-map.yaml and build system-map.html.")
    parser.add_argument("folder", nargs="?", type=Path, default=Path(__file__).resolve().parent,
                        help="the folder that holds system-map.yaml; this script's own by default")
    parser.add_argument("--done", action="store_true", help="fail while anything is left to do")
    parser.add_argument("--steps", action="store_true", help="also print every step of every walkthrough")
    args = parser.parse_args()
    here = args.folder.resolve()
    try:
        page, left, steps = build(here)
    except ValueError as error:
        sys.exit(f"system-map.html not written:\n{error}")
    (here / "system-map.html").write_text(page, encoding="utf-8")
    if args.steps:
        print(steps)
    print("system-map.html written")
    for item in left:
        print(f"left: {item}")
    if args.done and left:
        sys.exit(1)


if __name__ == "__main__":
    main()
