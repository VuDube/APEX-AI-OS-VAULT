# APEX-AI-OS-VAULT

**Private companion repository to [`VuDube/APEX-AI-OS`](https://github.com/VuDube/APEX-AI-OS).**
Everything in this repository is confidential by default: private capabilities,
protected configuration references, release-credential governance and audit
records.

**Visibility requirement:** this repository MUST remain **private**
(ProductBrief §5.2; ADR-0001). The owner asserted privacy on 2026-12-17;
verify under Settings → General → Danger Zone. If this repo is ever public,
treat it as a security incident (see `SECURITY.md`).

## Structure (created as content arrives — no placeholder files)

| Path | Purpose | State |
|---|---|---|
| `apps/<slug>/` | Confidential application source + manifests | empty until a real app project exists |
| `private-skills/` · `private-agents/` · `private-prompts/` · `private-workflows/` | Private capability overrides | empty until content exists |
| `configurations/` | Host configuration **templates** (safe null values) | agora / dsh / antigravity templates present |
| `signing/` | Signing governance: inventory (references only) + recovery procedure | inventory empty; recovery documented, untested |
| `credentials/` | Rules for credential references | rules only — **never store secret values here** |
| `private-documentation/` | Internal boundary and operations docs | boundary rules present |
| `audit-records/` | Dated audit + decision records | bootstrap record present |
| `release-records/` | Per-release evidence records | empty until first release |
| `.github/workflows/` | Private validation + prepared signing bootstrap | 2 workflows |

## Boundary rules (binding)

1. **Vault → public transfers are allowlist-based and reviewed** — never a
   mirror. Every transfer needs: file list + purpose, owner authorisation,
   secret scan, licence check, provenance record on the public side
   (`core/security-policy.md` S2, ADR-0001).
2. **No secret values in Git.** Keys, passwords, tokens and keystores live in
   GitHub Actions secrets/environments or an approved external secret
   manager. `signing/` and `credentials/` hold references and procedures
   only.
3. **Public content enters freely via pinned refs** (releases/commits of
   `APEX-AI-OS`); no duplication of public source.
4. **Fail closed:** if any doubt exists about whether content may go public,
   it stays private until reviewed.

## Operations

- See `PRIVATE-OPERATIONS.md` for day-to-day operating procedures
  (bootstrap, releases, audits, incident handling).
- Signing status: **prepared, not executed** (ADR-0005) — the bootstrap
  workflow requires one-time owner authorisation and a protected
  environment; no signing identity exists yet; key inventory is empty.
