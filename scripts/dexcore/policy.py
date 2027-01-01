"""
PR policy for every dex (always executed from the trusted base branch in CI).

Enforces:
  1. No silent deletion of existing findings/*.md (set `withdrawn: true` instead).
  2. Strict authorship ownership: contributors may add new findings and edit/update
     their OWN existing findings (matching `@handle` in `discoverer:` / `github:` on
     the base branch), but may NOT modify another author's finding, assets, or code.
  3. Non-maintainers may only touch files under `findings/`.
  4. Tiered per-user open PR rate limit for new findings (non-maintainers):
     follow-ups and updates to existing findings are exempt; established contributors
     (>= 5 merged PRs) get a higher open-PR cap (`established_max_open_prs` vs 10).
  5. Only maintainers may add, change or remove a `notice`. Every other edit is free, because old versions stay visible.
  6. Anything the dex adds in the file that `rules` names in dex.json.
"""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import re
import ssl
import subprocess
import sys
from dataclasses import dataclass
import urllib.parse
import urllib.request
from typing import Any

try:
    import yaml
except ImportError:
    print("ERROR: PyYAML is required (`pip install pyyaml`).", file=sys.stderr)
    sys.exit(2)

from . import config
from .notices import notice_errors

try:
    import certifi
    SSL_CTX = ssl.create_default_context(cafile=certifi.where())
except ImportError:
    SSL_CTX = ssl.create_default_context()

DEX = config.load()
MAINTAINER_ASSOCS = {"OWNER", "MEMBER", "COLLABORATOR"}
# Lowercase GitHub logins treated as maintainers even when org membership is private
# (GitHub reports private org members as CONTRIBUTOR on public-repo PR events).
MAINTAINER_LOGINS = DEX.maintainers
# Lowercase GitHub logins explicitly exempted from the open-PR rate limit
# (still subject to ownership, deletion, findings/** scope, and payload guardrails).
RATE_LIMIT_WHITELIST = DEX.rate_limit_exempt
ESTABLISHED_MIN_MERGED_PRS = 5
ESTABLISHED_MAX_OPEN_PRS = DEX.established_max_open_prs
HANDLE_RE = re.compile(r"@([A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?)")
MAX_PR_FILES = 100
MAX_PR_TOTAL_BYTES = 5 * 1024 * 1024  # 5 MB total per PR for non-maintainers


@dataclass(frozen=True)
class Change:
    """What a dex's own rules get to see about a pull request."""

    cwd: str
    base_ref: str
    is_maintainer: bool
    paths: tuple[str, ...]
    existing_slugs: tuple[str, ...]
    """Findings that were already published and that this PR touches."""
    slugs: tuple[str, ...]
    """Every finding this PR touches, counting the parents of follow-ups."""

    def git(self, *args: str) -> str:
        return git_out(list(args), self.cwd)[1]

    def page(self, slug: str) -> Path:
        return Path(self.cwd) / "findings" / f"{slug}.md"


def git_out(args: list[str], cwd: str) -> tuple[int, str]:
    p = subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True)
    return p.returncode, p.stdout


def extract_finding_slug(path: str) -> str | None:
    m = re.match(r"^findings/([^/]+)\.md$", path)
    if m and not m.group(1).startswith("_"):
        return m.group(1)
    m2 = re.match(r"^findings/(?:assets|code)/([^/]+)/", path)
    if m2:
        return m2.group(1)
    return None


def extract_followup_key(path: str) -> tuple[str, str] | None:
    """Return (parent_slug, followup_slug) for findings/followups/<parent>/<slug>.md or its assets."""
    m = re.match(r"^findings/followups/([^/_][^/]*)/([^/_][^/]*)\.md$", path)
    if m:
        return m.group(1), m.group(2)
    m2 = re.match(r"^findings/followups/([^/_][^/]*)/(?:assets|code)/([^/_][^/]*)/", path)
    if m2:
        return m2.group(1), m2.group(2)
    return None


def base_followup_owners(base_ref: str, parent: str, slug: str, cwd: str) -> tuple[bool, set[str]]:
    """Return (exists_on_base, lowercase_owner_handles) for an existing follow-up on the base branch."""
    rc, txt = git_out(["show", f"{base_ref}:findings/followups/{parent}/{slug}.md"], cwd)
    if rc != 0 or not txt.startswith("---"):
        return False, set()
    parts = txt.split("---", 2)
    if len(parts) < 3:
        return True, set()
    try:
        meta: dict[str, Any] = yaml.safe_load(parts[1]) or {}
    except Exception:
        return True, set()

    owners: set[str] = set()
    for field in ("author", "discoverer", "github", "maintainers"):
        val = meta.get(field)
        if not val:
            continue
        items = val if isinstance(val, list) else [val]
        for item in items:
            s = str(item).strip()
            for hm in HANDLE_RE.finditer(s):
                owners.add(hm.group(1).lower())
            if field in ("github", "maintainers"):
                clean = s.lstrip("@").strip()
                if re.match(r"^[A-Za-z0-9-]+$", clean):
                    owners.add(clean.lower())
    return True, owners


def base_finding_owners(base_ref: str, slug: str, cwd: str) -> tuple[bool, set[str]]:
    """Return (exists_on_base, lowercase_owner_handles) by reading the trusted base ref."""
    rc, txt = git_out(["show", f"{base_ref}:findings/{slug}.md"], cwd)
    if rc != 0 or not txt.startswith("---"):
        return False, set()
    parts = txt.split("---", 2)
    if len(parts) < 3:
        return True, set()
    try:
        meta: dict[str, Any] = yaml.safe_load(parts[1]) or {}
    except Exception:
        return True, set()

    owners: set[str] = set()
    for field in ("discoverer", "github", "maintainers"):
        val = meta.get(field)
        if not val:
            continue
        items = val if isinstance(val, list) else [val]
        for item in items:
            s = str(item).strip()
            for hm in HANDLE_RE.finditer(s):
                owners.add(hm.group(1).lower())
            if field in ("github", "maintainers"):
                clean = s.lstrip("@").strip()
                if re.match(r"^[A-Za-z0-9-]+$", clean):
                    owners.add(clean.lower())
    return True, owners


def front_matter(text: str) -> dict[str, Any] | None:
    parts = text.split("---", 2)
    try:
        meta = yaml.safe_load(parts[1]) if len(parts) == 3 and not parts[0].strip() else None
    except yaml.YAMLError:
        return None
    return meta if isinstance(meta, dict) else None


def count_author_merged_prs(repo: str, pr_author: str, headers: dict[str, str]) -> int | None:
    q = urllib.parse.quote(f"repo:{repo} is:pr is:merged author:{pr_author}")
    url = f"https://api.github.com/search/issues?q={q}&per_page=1"
    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=12, context=SSL_CTX) as resp:
            data = json.loads(resp.read().decode("utf-8", errors="replace"))
        if isinstance(data, dict):
            return int(data.get("total_count") or 0)
    except Exception:
        return None
    return None


def check_open_pr_rate_limit(repo: str, pr_author: str, max_open: int) -> str | None:
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    headers = {
        "User-Agent": f"{DEX.name}-pr-policy/1.0",
        "Accept": "application/vnd.github+json",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    total_merged = count_author_merged_prs(repo, pr_author, headers)
    effective_max = (
        max(max_open, ESTABLISHED_MAX_OPEN_PRS)
        if (total_merged is not None and total_merged >= ESTABLISHED_MIN_MERGED_PRS)
        else max_open
    )
    url = f"https://api.github.com/repos/{repo}/pulls?state=open&per_page=100"
    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=12, context=SSL_CTX) as resp:
            prs = json.loads(resp.read().decode("utf-8", errors="replace"))
        if not isinstance(prs, list):
            return None
        mine = [
            p for p in prs
            if isinstance(p, dict)
            and str((p.get("user") or {}).get("login") or "").lower() == pr_author.lower()
        ]
        if len(mine) > effective_max:
            return (
                f"Rate limit: `@{pr_author}` currently has {len(mine)} open PRs "
                f"(limit: {effective_max}). Wait for existing PRs to be reviewed or bundle "
                f"related candidates into a single batch finding (`batch_count:`)."
            )
    except Exception as exc:
        print(f"WARN: could not check open PR rate limit ({exc}); skipping.", file=sys.stderr)
    return None


def removed_references(cwd: str, removed: set[str]) -> list[str]:
    """Check unchanged findings too. The PR checker only sees added or modified files."""
    if not removed:
        return []
    root = Path(cwd).resolve()
    deleted = {root / name for name in removed}
    errors = []
    findings = root / "findings"
    pages = [*findings.glob("*.md"), *findings.glob("followups/*/*.md")]
    for page in pages:
        if page.name.startswith("_") or page.is_symlink() or not page.is_file():
            continue
        parts = page.read_text(encoding="utf-8", errors="replace").split("---", 2)
        if len(parts) != 3 or parts[0]:
            continue
        try:
            meta = yaml.safe_load(parts[1])
        except yaml.YAMLError:
            continue  # Syntax errors are handled by the finding checker.
        if not isinstance(meta, dict):
            continue
        refs = []
        for block, keys in (
            ("images", ("cutout", "cutouts", "figure", "before", "after")),
            ("viewer_data", ("cutout_image", "cutout_images", "figure_image", "orbits_file")),
            ("reproduce", ("files",)),
        ):
            data = meta.get(block)
            if isinstance(data, dict):
                for key in keys:
                    value = data.get(key)
                    refs.extend(value if isinstance(value, list) else [value])
        for ref in refs:
            if isinstance(ref, dict):
                ref = ref.get("src") or ref.get("path") or ref.get("file") or ref.get("url")
            if not isinstance(ref, str) or ref.strip().startswith(("https://", "http://")):
                continue
            if (root / ref.strip().lstrip("./")).resolve() in deleted:
                errors.append(f"`{page.relative_to(root)}` still references removed file `{ref}`.")
    return errors


def main() -> int:
    ap = argparse.ArgumentParser(description=f"Enforce {DEX.name} PR ownership and rate-limit policy.")
    ap.add_argument("--base-ref", default="origin/main")
    ap.add_argument("--pr-author", required=True)
    ap.add_argument("--author-association", default="NONE")
    ap.add_argument("--repo", default=DEX.repo)
    ap.add_argument("--max-open-prs", type=int, default=10)
    ap.add_argument("--cwd", default=os.environ.get(DEX.root_env) or os.getcwd())
    args = ap.parse_args()

    author_lc = args.pr_author.strip().lower()
    is_maintainer = args.author_association.upper() in MAINTAINER_ASSOCS or author_lc in MAINTAINER_LOGINS

    rc, diff_txt = git_out(["diff", "--name-status", "--no-renames", "-z", f"{args.base_ref}...HEAD"], args.cwd)
    if rc != 0:
        print(f"ERROR: git diff against {args.base_ref} failed.", file=sys.stderr)
        return 1

    errors: list[str] = []
    touched_existing_slugs: set[str] = set()
    touched_existing_followups: set[tuple[str, str]] = set()
    adds_new_finding = False
    non_finding_paths: list[str] = []
    changed_paths: list[str] = []

    # Treat a rename as removal of the old path and addition of the new path.
    # NUL-separated paths preserve spaces, non-ASCII and other quoted filenames.
    removed: set[str] = set()
    fields = diff_txt.rstrip("\0").split("\0")
    for status, p in zip(fields[::2], fields[1::2]):
        changed_paths.append(p)
        if status.startswith("A") and re.match(r"^findings/[^/_][^/]*\.md$", p):
            adds_new_finding = True
        if not p.startswith("findings/"):
            non_finding_paths.append(p)
        if status.startswith("D"):
            if re.match(r"^findings/[^/]+\.md$", p) and not p.startswith("findings/_"):
                errors.append(
                    f"Do not delete `{p}` (set `withdrawn: true` with a dated entry under `## Corrections` instead)."
                )
            elif re.match(r"^findings/followups/[^/_][^/]*/[^/_][^/]*\.md$", p):
                errors.append(
                    f"Do not delete follow-up `{p}` (set `withdrawn: true` in its frontmatter instead)."
                )
            elif p.startswith("findings/"):
                removed.add(p)
        slug = extract_finding_slug(p)
        fkey = extract_followup_key(p)
        if slug:
            exists, _ = base_finding_owners(args.base_ref, slug, args.cwd)
            if exists:
                touched_existing_slugs.add(slug)
        elif fkey:
            fexists, _ = base_followup_owners(args.base_ref, fkey[0], fkey[1], args.cwd)
            if fexists:
                touched_existing_followups.add(fkey)
        elif p in (
            "findings/_template.md",
            "findings/followups/_template.md",
            "findings/_timestamps.json",
            *DEX.protected_files,
        ) and not is_maintainer:
            errors.append(f"Only repository maintainers may modify `{p}`.")

    if not is_maintainer:
        unique_changed = sorted(set(changed_paths))
        if len(unique_changed) > MAX_PR_FILES:
            errors.append(
                f"PR touches {len(unique_changed)} files (limit: {MAX_PR_FILES}). "
                f"Keep raw data out of git or link an external repo under `reproduce.repo`."
            )
        total_bytes = 0
        for rel_p in unique_changed:
            fp = os.path.join(args.cwd, rel_p)
            if os.path.isfile(fp):
                total_bytes += os.path.getsize(fp)
        if total_bytes > MAX_PR_TOTAL_BYTES:
            errors.append(
                f"Total PR payload is {total_bytes / (1024 * 1024):.2f} MB "
                f"(limit: {MAX_PR_TOTAL_BYTES / (1024 * 1024):.0f} MB)."
            )

    errors.extend(removed_references(args.cwd, removed))

    if non_finding_paths and not is_maintainer:
        sample = ", ".join(f"`{p}`" for p in non_finding_paths[:5])
        errors.append(
            f"Finding PRs from outside contributors may only touch `findings/**` (found: {sample})."
        )

    for slug in sorted(touched_existing_slugs):
        exists, owners = base_finding_owners(args.base_ref, slug, args.cwd)
        if not exists:
            continue
        if not is_maintainer and author_lc not in owners:
            owner_str = ", ".join(f"`@{o}`" for o in sorted(owners)) if owners else "original maintainer"
            errors.append(
                f"Ownership check failed: `@{args.pr_author}` cannot modify existing finding `{slug}` "
                f"(owned by {owner_str}). Submit a structured follow-up under `findings/followups/{slug}/<slug>.md` instead."
            )

    slugs = {extract_finding_slug(p) or (extract_followup_key(p) or (None,))[0] for p in changed_paths} - {None}
    for slug in sorted(slugs):
        page = Path(args.cwd) / "findings" / f"{slug}.md"
        if f"findings/{slug}.md" in changed_paths and page.is_file() and not page.is_symlink():
            rc, old = git_out(["show", f"{args.base_ref}:findings/{slug}.md"], args.cwd)
            before = front_matter(old) if rc == 0 else None
            errors.extend(notice_errors(slug, before, front_matter(page.read_text(encoding="utf-8", errors="replace")), is_maintainer))

    rules = config.load_rules(DEX)
    if rules:
        change = Change(args.cwd, args.base_ref, is_maintainer, tuple(changed_paths), tuple(sorted(touched_existing_slugs)), tuple(sorted(slugs)))
        errors.extend(str(e) for e in rules.policy_errors(change))

    for parent_slug, f_slug in sorted(touched_existing_followups):
        fexists, fowners = base_followup_owners(args.base_ref, parent_slug, f_slug, args.cwd)
        if not fexists:
            continue
        if not is_maintainer and author_lc not in fowners:
            owner_str = ", ".join(f"`@{o}`" for o in sorted(fowners)) if fowners else "original author"
            errors.append(
                f"Ownership check failed: `@{args.pr_author}` cannot modify existing follow-up "
                f"`findings/followups/{parent_slug}/{f_slug}.md` (owned by {owner_str})."
            )
        else:
            print(f"OK: @{args.pr_author} authorized to update existing follow-up '{parent_slug}/{f_slug}'.")

    if not is_maintainer and adds_new_finding and author_lc not in RATE_LIMIT_WHITELIST and args.max_open_prs > 0:
        rl_err = check_open_pr_rate_limit(args.repo, args.pr_author, args.max_open_prs)
        if rl_err:
            errors.append(rl_err)

    if errors:
        print("### PR policy failures", file=sys.stderr)
        for e in errors:
            print(f"- {e}", file=sys.stderr)
        return 1

    print(f"PR policy checks passed for @{args.pr_author} ({args.author_association}).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
