# Hermes Desktop App — Local Changes Branch

This repository is rooted at the local Hermes home directory:

`C:\Users\Rahat\AppData\Local\hermes`

## Branch layout

- `main` — tracks upstream `NousResearch/hermes-agent` `main`
- `master` — synchronized mirror of `main`
- `Hermes-Desktop-App-Local` — based on `main` with the local Hermes Desktop
  configuration backup added under `local-hermes/`

The local working copy uses sparse checkout so only `local-hermes/`,
`README.local.md`, and the repository ignore file are materialized in the live
Hermes home directory. Upstream source files stay in Git history/objects and are
not checked out over the Hermes runtime directory.

## Local changes included

- Default model changed from `opencode/glm-5.3-flash-free` to
  `opencode/deepseek-v4.1-flash-free` (`opencode-free-acp` provider).
- `opencode-free-acp` plugin refreshed to the 10 currently advertised free
  OpenCode models and patched default model.
- Sanitized current `config.yaml` snapshot with personal WhatsApp identifiers
  redacted.

No `.env`, `auth.json`, tokens, databases, sessions, logs, caches, or runtime
data are committed. Local runtime files are additionally blocked by
`.git/info/exclude`.

## Remotes

- `origin` — `https://github.com/NousResearch/hermes-agent.git`
- `fork` — `https://github.com/rahat-ansari/hermes-agent.git`

## Keeping in sync with upstream

```powershell
git fetch --depth=1 --filter=tree:0 origin main
git branch -f main FETCH_HEAD
```

Then update the fork's `main`/`master` through GitHub's upstream sync or a
fast-forward push. See `local-hermes/README.md` for verification details and
file listings.
