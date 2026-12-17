# Release Records

Evidence records for every vault-governed release (app releases, private
capability publications). One dated record per release, never deleted —
superseded records gain a `superseded_by` pointer.

Record template (created as a real release happens; no template-only files
are shipped):

```
release: <app-slug> <version> (<version_code>)
date: <UTC>
approval: <public-repo issue/PR ref>
gates: <ref to the recorded checklist run>
artifacts: apk sha256, checksums file ref
signature: fingerprint (from signing/key-inventory.json)
device: install/upgrade evidence ref or "not performed"
rollback: tested? yes/no + notes
post-verify: release asset re-fetched + checksum match result
```

Status at foundation: **empty** — no app exists yet (Phase 8).
