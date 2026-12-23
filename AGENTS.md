# Kritva Studio Agent Instructions

## Authority
- The project owner decides architecture, scope, security posture and releases. AI agents provide advice and evidence only.
- `kritva-program` owns central decisions, baseline, approvals, gate closures and V2 program status. A local proposal is not an approved program task or milestone.
- Studio implementation belongs in this repository, `kritva-studio`; Studio planning and acceptance belong in `kritva-program` (owner decision, 2026-12-22; see README.md, Ownership and Escalation). This does not authorise implementation.

## Studio boundary
Studio is intended to own workspace and project handling, capability discovery and developer workflows. It does not own or redefine Core, Sense, Motion, Mind, Skill or SDK contracts, Control Plane implementation or authorization, simulator implementation, hardware drivers or robot safety policy. If an upstream contract is missing or unclear, raise it with the owning repository; do not invent a Studio-only substitute.

## Planning only
No Studio code, dependency or runtime architecture is added until the owner approves an implementation plan. Task definitions here are proposals, not authorisation to start.

## Task lifecycle
PROPOSED, then APPROVED_PLAN (owner approves the plan), IN_PROGRESS, COMPLETE (implemented here, program acceptance pending). Credit and acceptance exist only in kritva-program. A local status never creates credit.

## Program governance
- Never modify central baseline, approvals, gate closures, workstreams or generated program views from this repository.
- Scope or acceptance changes to KOS-STUDIO tasks need a reviewed kritva-program change.
- A local merge, tag or CI pass does not close a central milestone.

## Evidence
Do not claim a check passed unless it ran on the exact commit. An unimplemented gate is NOT_IMPLEMENTED, never PASS. Simulation evidence is never physical or safety validation.

## Git and security
Work on branches and pull requests; do not push to `main`. Use `type(scope): summary` and exactly one `Task:` or `Tasks:` footer; `Tasks: None (reason)` only for docs or chore. Do not add AI-session trailers or session links; the commit-message check rejects them. Every push command comes with its pull-request text (default). Whenever you give or run a command that pushes a branch, put the PR text in the same instruction: a `gh pr create --draft --base main --head <branch> --title "<type(scope): summary>" --body-file - <<'EOF' ... EOF` block directly after the push, with a body that follows `.github/PULL_REQUEST_TEMPLATE.md` (every heading, with "Not applicable" where it does not apply). Never hand over a push command without it, and never put a `Claude-Session:` line or session link in the PR text. Never commit credentials, tokens, private keys, production or personal data.
