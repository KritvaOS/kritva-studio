# Contributing

1. Branch from `main`; open a pull request using `.github/PULL_REQUEST_TEMPLATE.md`. Do not push to `main`.
2. Run `make check` before pushing.
3. Commit format: `type(scope): summary`, then one `Task: KOS-STUDIO-00N` or `Tasks: ...` footer. Docs and chore commits that implement no task use `Tasks: None (reason)`.
4. Do not add AI-session trailers or session links. `Co-Authored-By:` is allowed.
5. Changing a task's scope or acceptance criteria needs a matching reviewed change in `kritva-program`.
6. Planning records are proposals until the owner approves them and the program records the approval.
7. Every push command comes with its pull-request text (default). Whenever you give or run a command that pushes a branch, put the PR text in the same instruction: a `gh pr create --draft --base main --head <branch> --title "<type(scope): summary>" --body-file - <<'EOF' ... EOF` block directly after the push, with a body that follows `.github/PULL_REQUEST_TEMPLATE.md` (every heading, with "Not applicable" where it does not apply). Never hand over a push command without it, and never put a `Claude-Session:` line or session link in the PR text.
