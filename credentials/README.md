# Credentials — Rules of Engagement

**This directory contains no credentials. It never will.**

Secret values (API keys, tokens, passwords, keystores) live ONLY in:

1. GitHub Actions repository/environment secrets (protected environments),
   or
2. an owner-approved external secret manager.

What MAY be recorded here (as reference entries, one file per rotation
log entry in `audit-records/`, not per credential):

- Secret **names** (e.g. `SIGNING_KEYSTORE__APPSLUG__BASE64`)
- Which environment protects them
- Scope descriptions and rotation dates
- The procedure reference used to provision them (e.g. signing bootstrap)

## Violation handling

If a secret value is ever found in this repository:

1. Treat as exposed immediately (it is in Git history).
2. Revoke/rotate the credential first.
3. Remove the file and record the incident in `audit-records/`.
4. Consider history-scrubbing (owner-approved destructive action) — history
   rewrite does not remove exposure; rotation does.
