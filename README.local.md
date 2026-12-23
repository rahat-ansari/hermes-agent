# Hermes Desktop App — Local Home Repository

This repository is rooted at the local Hermes home directory:

`C:\Users\Rahat\AppData\Local\hermes`

## Safety

The Hermes home contains API keys, OAuth tokens, session databases, logs, caches,
downloaded runtimes, and a nested `hermes-agent` checkout. The root `.gitignore`
is deny-by-default (`*`) and only allowlists:

- `.gitignore`
- `README.local.md`
- `local-hermes/` — sanitized backup of local changes, config diff, full
  sanitized config snapshot, and patched plugin source snapshot

No `.env`, `auth.json`, tokens, databases, sessions, logs, caches, runtime
data, or the live `plugins/` / `hermes-agent/` directories are committed. The
patched plugin is captured as a source copy under `local-hermes/opencode-free-acp/`
because the live plugin directory contains its own `.git` metadata.

## Branches

- `main` — tracks upstream `NousResearch/hermes-agent` `main`
- `master` — synchronized mirror of `main`
- `Hermes-Desktop-App-Local` — current local changes (orphan branch rooted at the
  Hermes home directory)

The `main`/`master` refs point at upstream Hermes Agent source commits and are
not intended to be checked out in this live Hermes home directory. Stay on
`Hermes-Desktop-App-Local` for local configuration work.

## Local changes included

- Default model changed from `opencode/glm-5.3-flash-free` to
  `opencode/deepseek-v4.1-flash-free` (`opencode-free-acp` provider).
- `opencode-free-acp` plugin refreshed to the 10 currently advertised free
  OpenCode models and patched default model.
- See `local-hermes/README.md` for verification details and file listings.

## Remotes

- `origin` — `https://github.com/NousResearch/hermes-agent.git`
- `fork` — `https://github.com/rahat-ansari/hermes-agent.git`

## Refreshing upstream main/master

```powershell
git fetch --depth=1 --filter=tree:0 origin main
git branch -f main FETCH_HEAD
git branch -f master FETCH_HEAD
```

Then update the fork through GitHub's upstream sync (or push `main`/`master` if
you have permission and the fork is a fast-forward).
