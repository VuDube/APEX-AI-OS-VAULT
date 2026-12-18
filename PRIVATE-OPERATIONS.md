# Private Operations — APEX-AI-OS-VAULT

**Version:** 1.1.0 · **Date:** 2026-12-18

Day-to-day operating procedures for the private vault.

## O-1 · Consuming the public repository

1. Pin a release tag or commit SHA of `VuDube/APEX-AI-OS` in the consuming
   file/manifest.
2. Never copy public content into the vault for editing; override via
   `private-skills/` etc. with a documented `overrides:` reference to the
   pinned public source.

## O-2 · Adding private capabilities

1. Create the capability under the matching `private-*/` directory with a
   complete contract (same rules as public: schemas apply via
   `quality/validators` in the public repo).
2. Mark `x-apex-provenance: private` in its metadata (vault-only value;
   never pushed public).
3. Record the addition in `audit-records/` (dated entry: what, why, owner).

## O-3 · Vault → public transfer (allowlist procedure)

1. List exact files + purpose.
2. Owner authorisation (issue/PR comment on the public repo).
3. Secret/privacy scan over the exact files.
4. Licence check (any imported material follows ADR-0002).
5. Public side records provenance; vault side records the approval ref.
6. Never transfer: credentials, signing references with resolving power,
   personal data, confidential project names.

## O-4 · App releases (Phase 8 — inactive)

Until the signing bootstrap executes (ADR-0005), no app release operations
are possible. When active, releases follow the public repo's
`workflows/android-app-factory.md`; evidence records land in
`release-records/`; the private release workflow is added at that point
(no stub workflows are shipped now, per ProductBrief §16.3).

## O-5 · Audits and drift

1. Quarterly: re-run boundary review (this file + public security policy).
2. On upstream pin changes: follow the public repo's
   `workflows/upstream-update-review.md`; record decisions here.
3. Every audit lands in `audit-records/` with date, scope, findings.

## O-6 · Secret lifecycle

1. Provision only through approved paths (signing bootstrap for keystores;
   manual GitHub secrets UI/API for others, done by the owner).
2. Rotate on schedule or suspicion; document rotations in
   `audit-records/` (dates + scope, never values).
3. Compromise: revoke first, then follow SECURITY.md incident order.

## O-7 · Visibility and Actions billing (recorded 2026-12-18)

1. 2026-12-18: the owner temporarily made this repository PUBLIC.
   Cause: the free tier's included Actions minutes for private
   repositories were exhausted, so every job start was rejected before
   any runner was allocated (planned -> failed within seconds, zero
   steps, no logs; `private-validation` runs #6 and #7 are the recorded
   instances). Public repositories get free Actions minutes, which
   unblocks CI while the vault is public.
2. Rules while public: no new private-only content may be pushed; the
   boundary rules and the strict secret scan (`private-validation`,
   `--all`) still apply to every push.
3. ADR-0001 (vault must be private) resumes the moment the owner
   reverts visibility. To keep Actions working afterwards, either stay
   within the included private-repo minutes or raise the Actions
   spending limit (owner setting, Billing & Licensing).
4. `signing-bootstrap` remains dispatch-only and gated per ADR-0005:
   protected `signing` environment (owner as required reviewer) plus a
   short-lived `BOOTSTRAP_TOKEN`, revoked immediately after the run.
