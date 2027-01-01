"""What one dex tells the shared code about itself. Read from `dex.json`, next to this folder.

Only a dex's maintainers can change that file, because contributors may only touch `findings/`.
A missing, unreadable or unknown setting stops the run, so a typo never loosens a rule.
"""
from __future__ import annotations

import importlib.util
import json
import re
from dataclasses import dataclass
from pathlib import Path
from types import ModuleType

SCRIPTS = Path(__file__).resolve().parent.parent

# A dex may choose a lower number, never a higher one.
LIMITS = {"established_max_open_prs": 50, "sweep_prs": 100, "sweep_merges": 60}


class ConfigError(Exception):
    pass


@dataclass(frozen=True)
class Dex:
    name: str
    repo: str
    site: str = ""
    maintainers: frozenset[str] = frozenset()
    rate_limit_exempt: frozenset[str] = frozenset()
    protected_files: tuple[str, ...] = ()
    rules: str = ""
    merged_note: str = ""
    established_max_open_prs: int = 50
    sweep_prs: int = 50
    sweep_merges: int = 15

    @property
    def root_env(self) -> str:
        return f"{self.name.upper()}_REPO_ROOT"

    @property
    def status_context(self) -> str:
        return f"{self.name}/check-finding"


def parse(data: object) -> Dex:
    if not isinstance(data, dict):
        raise ConfigError("dex.json must hold one object")
    unknown = set(data) - set(Dex.__dataclass_fields__)
    if unknown:
        raise ConfigError(f"dex.json has unknown settings: {', '.join(sorted(unknown))}")
    out: dict[str, object] = {}
    for key, value in data.items():
        if key in LIMITS:
            if type(value) is not int or not 1 <= value <= LIMITS[key]:
                raise ConfigError(f"dex.json: `{key}` must be a whole number from 1 to {LIMITS[key]}")
            out[key] = value
        elif key in ("maintainers", "rate_limit_exempt", "protected_files"):
            if not isinstance(value, list) or not all(isinstance(v, str) and v.strip() for v in value):
                raise ConfigError(f"dex.json: `{key}` must be a list of names")
            out[key] = tuple(value) if key == "protected_files" else frozenset(v.strip().lower() for v in value)
        elif isinstance(value, str):
            out[key] = value.strip()
        else:
            raise ConfigError(f"dex.json: `{key}` must be text")
    if not re.fullmatch(r"[a-z][a-z0-9]*", str(out.get("name") or "")):
        raise ConfigError("dex.json needs a `name` in lowercase letters")
    if not re.fullmatch(r"[\w.-]+/[\w.-]+", str(out.get("repo") or "")):
        raise ConfigError("dex.json needs a `repo`, such as dexes-org/pastdex")
    if out.get("site") and not re.fullmatch(r"https://[\w.-]+", str(out["site"])):
        raise ConfigError("dex.json: `site` must look like https://example.org")
    if out.get("rules") and not re.fullmatch(r"[a-z_][a-z0-9_]*", str(out["rules"])):
        raise ConfigError("dex.json: `rules` must name a file in scripts/, without .py")
    return Dex(**out)  # type: ignore[arg-type]


def load(scripts: Path = SCRIPTS) -> Dex:
    try:
        return parse(json.loads((scripts / "dex.json").read_text(encoding="utf-8")))
    except (OSError, ValueError) as exc:
        raise ConfigError(f"cannot read dex.json: {exc}") from exc


def load_rules(dex: Dex, scripts: Path = SCRIPTS) -> ModuleType | None:
    """The dex's own extra rules. They can only add refusals. Naming a file that will not load stops the run."""
    if not dex.rules:
        return None
    path = scripts / f"{dex.rules}.py"
    spec = importlib.util.spec_from_file_location(dex.rules, path)
    if not path.is_file() or spec is None or spec.loader is None:
        raise ConfigError(f"dex.json names rules in {path.name}, which does not exist")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    if not callable(getattr(module, "policy_errors", None)):
        raise ConfigError(f"{path.name} needs a `policy_errors(change)` function")
    return module
