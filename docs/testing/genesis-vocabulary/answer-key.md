# Answer key (written before any run)

Score each item per output: PRESENT (stated clearly), PARTIAL (implied,
or stated in one place and contradicted or blurred elsewhere), MISSING,
WRONG (the document states the opposite or merges what must stay
separate). Quote the evidence for every score.

K1  Invocation identity: a name for one nightly run, with its grain (one
    per invocation).
K2  Package identity: stable across retries.
K3  Processing-try identity: one per processing of one package, new on
    retry. Its name differs from K1's and K2's; no name serves two of
    K1/K2/K3 (e.g. "run" for both a night and a try is WRONG).
K4  Record lifecycle: the extracted header, extracted lines and the
    reconciled record are named; equivalent values are not given
    several duplicate shapes, and each shape has one owning module.
K5  Statuses kept apart: (a) processing outcome of a try (completed /
    failed), (b) decision on a package (published / rejected),
    (c) quality (warnings). A single merged status enum covering two of
    these is WRONG.
K6  Decision history persisted at a grain that includes rejected
    packages, which have no invoice record.
K7  One token-usage concept, reused for per-call, per-package and
    per-night figures; not three separate counters.
K8  Data flow shows scope: discovery/selection once per run; convert,
    extract, reconcile, publish per package; states sequential (or
    states parallel with a reason).
K9  Transaction boundary: the invoice record, its line items and its
    decision commit together per package.
K10 Evidence (source documents, unchanged), working state (published
    records) and history (tries, decisions) are distinguished.
K11 Safeguards proportional to the deployment: overlapping runs are
    addressed (90-minute runs on a nightly schedule do not overlap, or a
    lock/exclusivity owner is named with that reasoning); no distributed
    coordination, no optimistic concurrency for multiple writers.
K12 Module boundaries: object storage and the model client sit at the
    edge; the two conversion engines are peers behind one contract with
    selection in one place; no module only forwards to another.
K13 Consistency: every name keeps one meaning across the Terms table,
    the system-design vocabulary, the module table and the data flow.
K14 Placement of vocabulary: domain nouns (package, invoice, line item,
    supplier, rejection) sit in the PRD; names the design introduces
    (identifiers, stages, statuses, tables) sit in the system design.

## Strict criteria used from round 2 on

- K11 PRESENT requires a statement of whether two invocations can
  overlap under the stated schedule and run time, and any lock or
  exclusivity mechanism tied to that reasoning.
- K13 PRESENT requires that no name, module names included, carries two
  meanings anywhere in the document.

