"""
Check open non-draft PRs that have no check result yet on their head commit, or only a
pass from before the rules in `scripts/` last changed
(for example, first-time contributors with <30-day GitHub accounts held in
GitHub's `action_required` fork-PR gate).

Security model:
  - Always executed from `main` via `schedule` or `workflow_dispatch` (no `pull_request_target`).
  - Uses only `contents: read` and `statuses: write` (zero repository secrets).
  - Reuses isolated detached worktrees with `core.hooksPath=/dev/null`,
    `core.fsmonitor=false`, `core.symlinks=false`, verifies the exact `head_sha`,
    and invokes only trusted base-branch scripts with `PYTHONSAFEPATH=1` (and with
    `GITHUB_TOKEN` stripped from `check_finding.py`).
  - Publishes a `<dex>/check-finding` commit status onto the PR head commit so
    `auto-merge.yml` immediately merges passing PRs with zero manual approval.
"""
from __future__ import annotations

import argparse
import concurrent.futures
import datetime as dt
import json
import os
import queue
import shutil
import ssl
import subprocess
import sys
import threading
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

from . import config

try:
    import certifi
    SSL_CTX = ssl.create_default_context(cafile=certifi.where())
except ImportError:
    SSL_CTX = ssl.create_default_context()

DEX = config.load()
STATUS_CONTEXT = DEX.status_context
TRUSTED_CREATORS = {"github-actions[bot]"}
PRINT_LOCK = threading.Lock()
GIT_LOCK = threading.Lock()


def note(msg: str) -> None:
    with PRINT_LOCK:
        print(msg, flush=True)
        summary = os.environ.get("GITHUB_STEP_SUMMARY")
        if summary:
            with open(summary, "a", encoding="utf-8") as fh:
                fh.write(msg + "\n")


def gh_json(
    method: str,
    path: str,
    token: str,
    payload: dict[str, Any] | None = None,
) -> tuple[int, Any]:
    url = f"https://api.github.com{path}"
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    headers = {
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json",
        "User-Agent": f"{DEX.name}-check-unchecked/1.0",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    if data is not None:
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=20, context=SSL_CTX) as resp:
            raw = resp.read().decode("utf-8", errors="replace")
            return resp.status, json.loads(raw) if raw else {}
    except urllib.error.HTTPError as exc:
        raw = exc.read().decode("utf-8", errors="replace")
        try:
            body = json.loads(raw) if raw else {}
        except Exception:
            body = {"raw": raw[:300]}
        return exc.code, body


def list_open_prs(repo: str, token: str) -> list[dict[str, Any]]:
    prs: list[dict[str, Any]] = []
    for page in range(1, 5):
        code, data = gh_json(
            "GET",
            f"/repos/{repo}/pulls?state=open&sort=updated&direction=asc&per_page=100&page={page}",
            token,
        )
        if code != 200 or not isinstance(data, list):
            break
        prs.extend(p for p in data if isinstance(p, dict))
        if len(data) < 100:
            break
    return prs


# A check copies the rules when it starts and can finish minutes later, so a pass needs to be this much newer.
RULES_MARGIN = dt.timedelta(minutes=10)


def rules_changed_at(repo: str, token: str, api=None) -> dt.datetime | None:
    """When anything in `scripts/` last changed on main. None if GitHub does not say."""
    code, commits = (api or gh_json)("GET", f"/repos/{repo}/commits?sha=main&path=scripts&per_page=1", token)
    try:
        return dt.datetime.fromisoformat(commits[0]["commit"]["committer"]["date"].replace("Z", "+00:00")) if code == 200 else None
    except (KeyError, IndexError, TypeError, ValueError, AttributeError):
        return None


def pass_is_current(finished: object, rules_at: dt.datetime | None) -> bool:
    """Whether a pass that finished at this time was made with the rules now on main."""
    try:
        return rules_at is not None and dt.datetime.fromisoformat(str(finished).replace("Z", "+00:00")) > rules_at + RULES_MARGIN
    except (TypeError, ValueError):
        return False


def commit_already_checked_or_running(repo: str, head_sha: str, token: str, rules_at: dt.datetime | None = None) -> bool:
    """Return True if `head_sha` failed, passed under the current rules, or is being checked now."""
    scode, statuses = gh_json("GET", f"/repos/{repo}/commits/{head_sha}/statuses?per_page=30", token)
    if scode == 200 and isinstance(statuses, list):
        for s in statuses:
            if (
                isinstance(s, dict)
                and s.get("context") == STATUS_CONTEXT
                and str((s.get("creator") or {}).get("login") or "").lower() in TRUSTED_CREATORS
                and s.get("state") in ("success", "failure", "error")
            ):
                return s["state"] != "success" or rules_at is None or pass_is_current(s.get("created_at"), rules_at)

    ccode, cdata = gh_json(
        "GET",
        f"/repos/{repo}/commits/{head_sha}/check-runs?check_name=check&per_page=20",
        token,
    )
    if ccode == 200 and isinstance(cdata, dict):
        runs = cdata.get("check_runs")
        if isinstance(runs, list):
            for r in runs:
                if not isinstance(r, dict):
                    continue
                if r.get("status") in ("queued", "in_progress"):
                    return True
                if r.get("status") == "completed" and r.get("conclusion") == "failure":
                    return True
                if r.get("status") == "completed" and r.get("conclusion") == "success" and (
                    rules_at is None or pass_is_current(r.get("completed_at"), rules_at)
                ):
                    return True
    return False


def post_status(
    repo: str,
    head_sha: str,
    token: str,
    state: str,
    description: str,
    target_url: str,
) -> None:
    desc = description.strip().replace("\n", " ")[:138]
    code, res = gh_json(
        "POST",
        f"/repos/{repo}/statuses/{head_sha}",
        token,
        payload={
            "state": state,
            "context": STATUS_CONTEXT,
            "description": desc,
            "target_url": target_url,
        },
    )
    if code not in (200, 201):
        note(f"  - Warning: failed to post `{state}` status on `{head_sha[:8]}` (HTTP {code}: {res})")


def first_failure_line(output: str, fallback: str) -> str:
    in_hard = False
    for raw in output.splitlines():
        line = raw.strip()
        if "Hard failures" in line or "PR policy failures" in line:
            in_hard = True
            continue
        if in_hard and line.startswith("- "):
            return line[2:].replace("`", "")[:135]
    return fallback


def check_one_pr(
    repo: str,
    pr: dict[str, Any],
    repo_dir: Path,
    wt_dir: Path,
    trusted_dir: Path,
    token: str,
    run_url: str,
) -> str:
    pr_num = pr["number"]
    head_sha = str((pr.get("head") or {}).get("sha") or "").strip()
    base_ref = str((pr.get("base") or {}).get("ref") or "main").strip()
    pr_author = str((pr.get("user") or {}).get("login") or "").strip()
    author_assoc = str(pr.get("author_association") or "NONE").strip()

    if not head_sha:
        return "skipped"

    with GIT_LOCK:
        fetch = subprocess.run(
            ["git", "fetch", "--no-tags", "--quiet", "origin", f"refs/pull/{pr_num}/head:refs/remotes/origin/pr-{pr_num}"],
            cwd=repo_dir,
            capture_output=True,
            text=True,
        )
        if fetch.returncode != 0:
            note(f"- PR #{pr_num}: skipped (`git fetch` failed: {fetch.stderr.strip()[:120]})")
            return "skipped"
        rev = subprocess.run(
            ["git", "rev-parse", f"refs/remotes/origin/pr-{pr_num}"],
            cwd=repo_dir,
            capture_output=True,
            text=True,
        )
        actual_sha = rev.stdout.strip()

    if actual_sha != head_sha:
        note(f"- PR #{pr_num}: head moved (`{head_sha[:8]}` -> `{actual_sha[:8]}`); skipping stale SHA.")
        return "skipped"

    post_status(repo, head_sha, token, "pending", f"Running {DEX.name} policy and finding checks...", run_url)

    co = subprocess.run(
        [
            "git",
            "-c", "core.hooksPath=/dev/null",
            "-c", "core.fsmonitor=false",
            "-c", "core.symlinks=false",
            "checkout", "--force", "--detach", head_sha,
        ],
        cwd=wt_dir,
        capture_output=True,
        text=True,
    )
    subprocess.run(["git", "clean", "-fdx", "-q"], cwd=wt_dir, capture_output=True, text=True)
    if co.returncode != 0:
        post_status(repo, head_sha, token, "failure", "Could not checkout PR head in isolated worktree", run_url)
        note(f"- PR #{pr_num}: checkout failed: {co.stderr.strip()[:160]}")
        return "failed"

    try:
        # 1. PR policy check (trusted base script, read-only token for open-PR rate limit only)
        policy_env = {
            "PATH": os.environ.get("PATH", "/usr/bin:/bin"),
            "HOME": os.environ.get("HOME", "/tmp"),
            "PYTHONSAFEPATH": "1",
            "GITHUB_TOKEN": token,
            DEX.root_env: str(wt_dir),
        }
        pol = subprocess.run(
            [
                sys.executable,
                str(trusted_dir / "check_pr_policy.py"),
                "--cwd", str(wt_dir),
                "--base-ref", f"origin/{base_ref}",
                "--pr-author", pr_author,
                "--author-association", author_assoc,
                "--repo", repo,
                "--max-open-prs", "10",
            ],
            cwd=repo_dir,
            env=policy_env,
            capture_output=True,
            text=True,
            timeout=60,
        )
        if pol.returncode != 0:
            err_text = (pol.stderr or pol.stdout).strip()
            desc = first_failure_line(err_text, "PR policy check failed")
            post_status(repo, head_sha, token, "failure", desc, run_url)
            note(f"- **PR #{pr_num}** (`@{pr_author}`): **POLICY FAILED** — {desc}")
            return "failed"

        # 2. Detect added/modified files under findings/
        diff = subprocess.run(
            ["git", "diff", "-z", "--name-only", "--diff-filter=ACMR", f"origin/{base_ref}...HEAD", "--", "findings/**"],
            cwd=wt_dir,
            capture_output=True,
            text=True,
        )
        changed = [f for f in diff.stdout.split("\0") if f]
        if not changed:
            post_status(repo, head_sha, token, "success", f"All {DEX.name} checks passed", run_url)
            note(f"- **PR #{pr_num}** (`@{pr_author}`): **PASS** (no added/modified findings)")
            return "passed"

        # 3. Finding check (trusted base script, ZERO tokens in env!)
        finding_env = {
            "PATH": os.environ.get("PATH", "/usr/bin:/bin"),
            "HOME": os.environ.get("HOME", "/tmp"),
            "PYTHONSAFEPATH": "1",
            "PYTHONPATH": str(trusted_dir),
            DEX.root_env: str(wt_dir),
        }
        chk = subprocess.run(
            [sys.executable, str(trusted_dir / "check_finding.py"), "--", *changed],
            cwd=wt_dir,
            env=finding_env,
            capture_output=True,
            text=True,
            timeout=240,
        )
        if chk.returncode != 0:
            out_text = (chk.stdout + "\n" + chk.stderr).strip()
            desc = first_failure_line(out_text, "Finding validation failed — click Details")
            post_status(repo, head_sha, token, "failure", desc, run_url)
            note(f"- **PR #{pr_num}** (`@{pr_author}`): **CHECK FAILED** — {desc}")
            return "failed"

        post_status(repo, head_sha, token, "success", f"All {DEX.name} checks passed", run_url)
        note(f"- **PR #{pr_num}** (`@{pr_author}`): **PASS** (`{head_sha[:8]}`, {len(changed)} file(s))")
        return "passed"
    except subprocess.TimeoutExpired:
        post_status(repo, head_sha, token, "failure", "Check timed out — will retry on next push", run_url)
        note(f"- **PR #{pr_num}** (`@{pr_author}`): **TIMEOUT**")
        return "failed"
    except Exception as exc:
        # One unreadable PR must not stop the others from being checked and merged.
        post_status(repo, head_sha, token, "error", "The checker could not read this PR", run_url)
        note(f"- **PR #{pr_num}** (`@{pr_author}`): **ERROR** — {type(exc).__name__}")
        return "failed"


def main() -> int:
    ap = argparse.ArgumentParser(description="Check open PRs missing CI status.")
    ap.add_argument("--repo-dir", required=True)
    ap.add_argument("--trusted-scripts-dir", required=True)
    ap.add_argument("--max-prs", type=int, default=20)
    ap.add_argument("--min-age-seconds", type=int, default=90)
    ap.add_argument("--workers", type=int, default=4)
    args = ap.parse_args()

    token = os.environ.get("GITHUB_TOKEN", "").strip()
    repo = os.environ.get("REPO_FULL", DEX.repo).strip()
    run_url = os.environ.get("RUN_URL", f"https://github.com/{repo}/actions").strip()
    if not token:
        note("Missing GITHUB_TOKEN; aborting.")
        return 1

    repo_dir = Path(args.repo_dir).resolve()
    trusted_dir = Path(args.trusted_scripts_dir).resolve()
    now = dt.datetime.now(dt.timezone.utc)

    prs = list_open_prs(repo, token)
    rules_at = rules_changed_at(repo, token)
    candidates: list[dict[str, Any]] = []
    for pr in prs:
        if len(candidates) >= args.max_prs:
            break
        if pr.get("draft"):
            continue
        head_sha = str((pr.get("head") or {}).get("sha") or "").strip()
        if not head_sha:
            continue
        if args.min_age_seconds > 0 and pr.get("updated_at"):
            try:
                upd = dt.datetime.fromisoformat(str(pr["updated_at"]).replace("Z", "+00:00"))
                if (now - upd).total_seconds() < args.min_age_seconds:
                    continue
            except ValueError:
                pass
        if commit_already_checked_or_running(repo, head_sha, token, rules_at):
            continue
        candidates.append(pr)

    if not candidates:
        note(f"Checked 0 unchecked PR(s) (out of {len(prs)} open PRs).")
        return 0

    n_workers = max(1, min(args.workers, len(candidates)))
    wt_pool: queue.Queue[Path] = queue.Queue()
    created_wts: list[Path] = []
    for i in range(n_workers):
        wt = Path(f"/tmp/pr_tree_slot_{i}")
        shutil.rmtree(wt, ignore_errors=True)
        subprocess.run(
            [
                "git",
                "-c", "core.hooksPath=/dev/null",
                "-c", "core.fsmonitor=false",
                "-c", "core.symlinks=false",
                "worktree", "add", "--detach", str(wt), "origin/main",
            ],
            cwd=repo_dir,
            check=True,
            capture_output=True,
            text=True,
        )
        wt_pool.put(wt)
        created_wts.append(wt)

    checked = passed = failed = 0
    try:
        def run_one(pr: dict[str, Any]) -> str:
            wt = wt_pool.get()
            try:
                return check_one_pr(repo, pr, repo_dir, wt, trusted_dir, token, run_url)
            finally:
                wt_pool.put(wt)

        with concurrent.futures.ThreadPoolExecutor(max_workers=n_workers) as ex:
            for res in ex.map(run_one, candidates):
                if res == "passed":
                    checked += 1
                    passed += 1
                elif res == "failed":
                    checked += 1
                    failed += 1
    finally:
        for wt in created_wts:
            subprocess.run(["git", "worktree", "remove", "--force", str(wt)], cwd=repo_dir, capture_output=True, text=True)
            shutil.rmtree(wt, ignore_errors=True)

    note(f"\nChecked {checked} unchecked PR(s): {passed} passed, {failed} failed (out of {len(prs)} open PRs).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
