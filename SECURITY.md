# Security — APEX-AI-OS-VAULT (Private)

**Report to:** contact **@VuDube** directly or use a private GitHub
vulnerability report. Do not open public issues referencing vault content.

## Non-negotiables

1. **Privacy of this repository.** Private visibility is a security
   control. Suspicion of public exposure: flip visibility immediately,
   rotate any referenced credentials, then investigate (owner).
2. **No secret values in Git.** Never commit keystores, keys, passwords,
   tokens, session cookies or personal data — in any file, template or
   comment. The scanning workflow guards this; humans remain the primary
   control.
3. **Boundary discipline.** Nothing from this repository moves to the
   public `APEX-AI-OS` without the allowlist transfer procedure
   (`private-documentation/boundary-rules.md`).
4. **Least privilege.** CI tokens here are read-only except the signing
   bootstrap path, which is `workflow_dispatch`-only, environment-protected
   and requires the one-time owner-authorised credential.

## Incident quick reference (ProductBrief §21.3 order)

1. stop distribution / revoke exposure source
2. quarantine affected artifacts
3. preserve logs and provenance
4. identify affected consumers
5. revoke exposed credentials
6. publish advisory (public repo, no private detail)
7. reviewed fix → 8. test → 9. verified replacement → 10. lessons learned
