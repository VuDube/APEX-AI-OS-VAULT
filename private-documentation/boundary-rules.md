# Vault–Public Boundary Rules

**Version:** 1.0.0 · **Owner:** VuDube

The authoritative statement of what may cross the vault→public boundary and
how. Enforced by review; CI on the public side fails on vault markers and
secret patterns (`core/security-policy.md` S2.2, ADR-0001).

## Direction 1 — Public → Vault (free, pinned)

Public releases/commits may be consumed freely via pinned refs. Overrides
of public capabilities live under `private-*/` with an `overrides:` note
referencing the pinned public source. No bulk duplication of public source.

## Direction 2 — Vault → Public (allowlist + review, per transfer)

Required, in order:

1. Exact file list + purpose statement.
2. Owner authorisation recorded on the public repo (issue/PR).
3. Secret and personal-data scan over the exact files.
4. Licence check (imports follow ADR-0002; upstream-restricted material
   never crosses).
5. Provenance record on the public side; approval reference recorded here
   (audit-records).
6. Transfer executes via reviewed PR on the public repo.

## Never crosses (absolute)

- Credential values, keystore material, bootstrap tokens.
- Personal data; confidential project identities/names not approved for
  publication.
- Upstream content whose licence forbids it.
- Unreviewed "harmless" config dumps (they often contain endpoints/IDs).

## Markers CI watches for on the public side

- Path fragments: `APEX-AI-OS-VAULT`, `signing/`, `credentials/`,
  `audit-records/`, `release-records/`
- Vault-only metadata values (`x-apex-provenance: private`)

A public CI failure on these is a boundary incident: fix at the source,
record in `audit-records/`, and review how it crossed.
