# Signing bootstrap executed - apex-companion (2026-12-28)

**Run:** signing-bootstrap #7, workflow_dispatch, commit `ed802655f` - GREEN
(https://github.com/VuDube/APEX-AI-OS-VAULT/actions/runs/52386793902)

## What was provisioned
- Persistent RSA-4096 identity for `io.apexaios.companion`, alias `apex-companion-signing`
- Certificate SHA-256 fingerprint: `B8DB4D00487F5AABCE80C55BA14EF58D5BE7F75550CBE02D95C9DBC60CA8E656`
- Secrets: SIGNING__APEX_COMPANION_{KEYSTORE_BASE64,KS_PASS,KEY_PASS,KEY_ALIAS,FINGERPRINT} (API-verified 201/PUT)
- `signing` environment created (no reviewers configured - sole-owner account; reviewers can be added in Settings -> Environments per the workflow header prerequisite)
- `BOOTSTRAP_TOKEN` deleted immediately after the run (one-time design honored)

## Defects found and fixed en route (each evidence-based, commit-referenced)
1. Run #5 (`adb8becb5`-> patched in `c98ff8c66`): provisioning step required PyNaCl which the runner image does not ship -> fail-loudly exit. Fix: pinned `pip install pynacl==1.5.0` in the step.
2. Run #5: generated keystore passwords traveled via GITHUB_ENV and GitHub renders job-level env in every later step's PUBLIC log header - contradicting the workflow's "masked values only" contract. Fix: passwords travel via 0600 runner-local files under `signing-work/` (shredded by the final step) + `::add-mask::` defense in depth. Impact assessment of the run-5 exposure: DEAD credentials - that run's keystore was shredded (`Shred` step green) and never provisioned, so no key material exists for the printed passwords.
3. Run #6 (`c98ff8c66` -> patched in `ed802655f`): inline sealed-box code passed the REST API's BASE64 public key to `nacl.public.PublicKey` as raw bytes -> `ValueError: public key must be exactly 32 bytes`. Fix: `PublicKey(key_b64, Base64Encoder())`.

## Mandatory follow-ups status (per workflow summary)
- Revoke the bootstrap credential: DONE (repository secret deleted; the credential value itself is the owner's PAT - owner may rotate it at will).
- Record fingerprint + secret names: DONE (signing/key-inventory.json, this file).
- Recovery drill R-3: still OPEN (owner-scheduled; signing/recovery-procedure.md).
