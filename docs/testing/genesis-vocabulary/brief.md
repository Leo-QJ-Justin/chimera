# Project brief: invoice package processing

A finance team receives source packages from suppliers. A package is a
zip file of related documents about one purchase: an invoice PDF, often
a delivery note, sometimes a scanned image. Suppliers drop packages into
an object-storage bucket during the day.

Each night, one scheduled job processes the packages that arrived since
the last run. For each package it converts the documents to text (text
PDFs with a PDF library, scans with an OCR engine), then makes two
language-model calls: one extracts the invoice header fields, the other
extracts the line items. It then reconciles the two outputs (line items
must sum to the header total, currency must agree) into one invoice
record, and publishes accepted records into the Postgres database that
analysts query.

What the stakeholders told us:

- Analysts query published invoice records and their line items.
- A package can fail (OCR crash, model timeout). Failed packages are
  tried again on a later night. Analysts want to see every processing
  try for a package, including failed ones, and why it failed.
- Some packages are rejected: a mandatory field is missing, or the
  reconciliation finds a conflict. Nothing is published for them, but
  analysts must see that the package was rejected and why.
- A record can be published with quality warnings (for example, a
  supplier name that matched no known supplier). Analysts filter on
  these warnings.
- Finance wants the language-model token cost per package and per
  night.
- The original source documents must be kept unchanged as evidence.
- Operations runs the job on one virtual machine with cron. Nobody else
  writes to the invoice tables.
- Volume: 200 to 2,000 packages a night. A run takes 20 to 90 minutes.
  The cron schedule is nightly.
