# Signing — Governance, Inventory and Recovery

**Status: prepared, not executed** (ADR-0005, owner decision 2026-12-17).
No signing identity exists yet. The bootstrap workflow
(`.github/workflows/signing-bootstrap.yml`) generates the persistent
per-app keystore during an authorised run and provisions protected
secrets. **No key material is ever stored in this repository.**

## Files

- `key-inventory.json` — per-application signing identity **references**:
  key id, certificate SHA-256 fingerprint, creation date, secret names.
  Empty until the first bootstrap. Fingerprints are public-safe; private
  keys never appear here.
- `recovery-procedure.md` — backup/restore/rotation design. Recovery
  claims stay **unverified** until a restore drill succeeds and is
  recorded.

## Rules (ProductBrief §15.5–15.7, AGENTS.md §10.3)

1. One persistent identity per application; never regenerate per release.
2. Secrets (keystore, passwords) live only in protected GitHub Actions
   secrets/environments; the bootstrap credential is revoked right after
   provisioning.
3. Certificate fingerprint is checked against the inventory before every
   release (mismatch = blocker).
4. Key compromise: revoke/rotate per `recovery-procedure.md` §Compromise.
