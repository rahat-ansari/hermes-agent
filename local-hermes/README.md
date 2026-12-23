# Hermes Desktop App — Local Changes

This directory is a backup of local Hermes Desktop configuration and plugin changes
as of 2026-12-23. It is stored on the `Hermes-Desktop-App-Local` branch of
`rahat-ansari/hermes-agent` so `main` can continue to track upstream
`NousResearch/hermes-agent`.

The full local Hermes home (`%LOCALAPPDATA%\hermes`) is not committed because it
contains credentials, sessions, logs, caches, and other machine-local state.
Only the non-secret configuration changes and the patched plugin are included.

## OpenCode free model configuration

`%LOCALAPPDATA%\hermes\config.yaml` — default model updated:

```yaml
model:
  default: opencode/deepseek-v4.1-flash-free
  provider: opencode-free-acp
  base_url: acp://opencode-free
  api_mode: chat_completions
```

- `config.model.yaml` contains the model block.
- `config.yaml.patch` contains the unified diff from the pre-change backup.

The active model was changed from the retired `opencode/glm-5.3-flash-free` to
`opencode/deepseek-v4.1-flash-free` (shown by OpenCode as
"DeepSeek V4.1 Flash 1214 Free" and by Hermes Desktop as
"DeepSeek V4.1 Flash Free").

## Patched provider plugin

`opencode-free-acp/` is a copy of the installed community plugin source after
the local patch. `opencode-free-acp.patch` shows the exact diff against
v0.4.0 (`0ef669a`).

Changes:

- `DEFAULT_MODEL` is now `opencode/deepseek-v4.1-flash-free`.
- `FREE_MODELS` lists the 10 free models advertised by OpenCode CLI v2.6.5:
  - `opencode/deepseek-v4.1-flash-free`
  - `opencode/big-pickle`
  - `opencode/flint-v1.1-free`
  - `opencode/hy4-flash-free`
  - `opencode/iceman-free`
  - `opencode/mimo-v2.6-flash-free`
  - `opencode/muse-ember-1.1-free`
  - `opencode/nemotron-3.5-lightning-free`
  - `opencode/nemotron-3.5-super-vl-free`
  - `opencode/subq-savant-1.4-free`
- Removed stale IDs `opencode/glm-5.3-flash-free` and `opencode/beam-free`.
- Updated `workspace/opencode.json` model references to the new default.
- Updated `tests/fake_acp.py` fixture to the new default.

Verification performed on 2026-12-23:

- Plugin offline test suite: 75 tests pass.
- Plugin smoke test: `ok: true`, `bridge_version: 0.4.0`, all 10 models.
- Hermes CLI one-shot inference: all 10 models returned `OK` with matching
  `usage_model`, `completed: true`, `failed: false`, exit 0.
- Hermes Desktop backend `/api/model/options?explicit_only=1`: provider
  `opencode-free-acp` returned all 10 models with
  `opencode/deepseek-v4.1-flash-free` as current.
- Hermes Desktop UI: model picker lists **DeepSeek V4.1 Flash Free** under
  **OPENCODE FREE (ACP)** as the selected model.

## Files

- `config.model.yaml` — active model block from local `config.yaml`
- `config.yaml.patch` — change to local `config.yaml`
- `config.sanitized.yaml` — full current local `config.yaml` snapshot with
  personal WhatsApp identifiers redacted
- `opencode-free-acp/` — patched plugin source copy
- `opencode-free-acp.patch` — patch against plugin commit `0ef669a`
