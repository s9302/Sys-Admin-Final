---
# Copy to exceptions/EXC-NNN.md. scripts/apply_exception.py reads this front matter.
id: EXC-NNN
status: proposed            # proposed -> approved -> (expired | closed); rejected
findings:                   # ledger keys (host, cve, package), exactly as in data/ledger.csv
  - { host: HOST, cve: CVE-YYYY-NNNNN, package: PACKAGE }
priority: P?                # highest priority among the findings
reason: no-fix-available    # no-fix-available | fix-breaks-function | canary-failure | outside-patch-mechanism
requester: NAME
approver: NAME              # must be the teammate who did NOT request it
created: YYYY-MM-DD
approved_on: null           # YYYY-MM-DD, set by the approver
expires: null               # at most approved_on + 14 days (policy.yml exceptions.max_days_lab)
poam: POAM-NNN
---

# EXC-NNN: short title

## Findings

| Host | CVE | Package | Priority | Due |
|---|---|---|---|---|

## Reason

Why the finding can't be remediated by its due date.

## Compensating control

What reduces the risk until the fix, and **how it was verified** (command, output, date, evidence file).

## Approval

- Requested by NAME on DATE.
- Approved by NAME (the other teammate) on DATE, expires DATE. Approval is recorded by editing this file
  (status, approved_on, expires) and committing it, then running `scripts/apply_exception.py`.

## POA&M

POAM-NNN in `docs/POAM.md`.
