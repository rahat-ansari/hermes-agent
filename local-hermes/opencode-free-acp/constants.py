"""Non-secret release settings; no discovery, network, or filesystem writes."""
from pathlib import Path

from .launcher import resolve_opencode

VERSION = "0.4.0"
PROVIDER = "opencode-free-acp"
DEFAULT_MODEL = "opencode/deepseek-v4.1-flash-free"
# Explicitly curated free IDs, never arbitrary strings ending in '-free'.
# ACP discovery intersects this list; inference checks live availability again.
# Refreshed 2026-12-23 against OpenCode v2.6.5 `opencode models` and the live
# ACP model catalog. The previous glm-5.3-flash-free and beam-free IDs are no
# longer advertised by the installed OpenCode CLI.
FREE_MODELS = (
    DEFAULT_MODEL,
    "opencode/big-pickle",
    "opencode/flint-v1.1-free",
    "opencode/hy4-flash-free",
    "opencode/iceman-free",
    "opencode/mimo-v2.6-flash-free",
    "opencode/muse-ember-1.1-free",
    "opencode/nemotron-3.5-lightning-free",
    "opencode/nemotron-3.5-super-vl-free",
    "opencode/subq-savant-1.4-free",
)
WORKSPACE = Path(__file__).resolve().parent / "workspace"


def opencode_command():
    """Resolve an operator-owned executable, never a model-supplied command."""
    return resolve_opencode()
