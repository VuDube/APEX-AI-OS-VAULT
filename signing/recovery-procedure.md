# Signing Recovery Procedure

**Version:** 1.0.0 · **Verification status:** documented, **restore drill
not yet executed** — recovery must not be claimed as possible until a drill
succeeds and is recorded in `audit-records/` (ProductBrief §15.6).

## R-1 · Key inventory (no material)

`key-inventory.json` records per app: key id, certificate SHA-256
fingerprint, secret names, created date. It never contains key material.

## R-2 · Backup design (to approve at bootstrap time)

Primary storage is GitHub Actions environment secrets (protected
environment `signing`). An additional owner-approved encrypted backup is
**optional and requires an approved design** before use; acceptable
patterns, in preference order:

1. Owner-held encrypted archive (age/BCRYPT-KDF 7z) stored outside GitHub,
   passphrase via approved secret manager.
2. Play App Signing enrolment (Google-managed app key; upload key still
   owner-protected) — decision belongs to a future Play-related ADR.

Plaintext keystore backups in ANY repository (including this one) are
prohibited.

## R-3 · Restore drill (mandatory before any recovery claim)

1. From protected storage, restore the keystore to a scratch environment.
2. Verify `keytool -list` identity matches `key-inventory.json`
   fingerprint.
3. Sign a test build; verify fingerprint equality.
4. Record drill date, environment, result in `audit-records/`.
5. Re-verify on schedule (quarterly) and after any secret migration.

## R-4 · Loss of a signing key

Consequence: apps signed with the lost identity cannot be updated in place
(Android treats a different key as a different app). Response:

1. Confirm the loss and which apps are affected (inventory).
2. Determine whether Play App Signing (if enrolled) still holds the app key
   — if so, reset the upload key and continue.
3. Otherwise: new identity + new applicationId or store-listed migration
   path; document user-facing impact honestly.
4. Record the incident in `audit-records/`.

## R-5 · Compromise (key or password suspected exposed)

1. Rotate: generate a replacement identity.
2. For distributed apps: plan a migration release (fingerprint change is
   user-visible for sideloaded apps — state it plainly).
3. Revoke/rotate any exposed bootstrap or CI credentials immediately.
4. Follow vault SECURITY.md incident order; publish an advisory on the
   public repo without private detail.
