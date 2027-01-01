"""
Trusted auto-merge runner for every dex (executed strictly from `main`
via `workflow_run` after `check-finding` passes; never checks out or executes PR code).

Guardrails before squash-merging:
  1. Resolves the open, non-draft PR matching the exact checked `WORKFLOW_RUN_HEAD_SHA`.
  2. Verifies via GitHub API that ALL changed files are under `findings/**` (never
     `.github/workflows/**`, `scripts/**`, or `findings/_template.md`), <= 100 files.
     This makes workflow tampering impossible because any PR modifying `.github/` is rejected.
  3. Accounts under 7 days old with < 5 merged PRs auto-merge too, capped at 3 new
     findings / 24h and 10 merged PRs / 24h in total. If the cap cannot be checked, the PR waits.
  4. Soft batching nudge + abuse/loop guardrails for new findings (non-maintainers):
     - Follow-ups (`findings/followups/**`) and updates to existing findings are exempt
       and are NOT counted toward the 24h new-finding caps or batching nudge.
     - Established contributors (>= 5 previously merged PRs): no low hard cap; once they
       pass 10 new-finding merges / 24h, auto-merge still proceeds and posts a non-blocking
       tip recommending `batch_count:` if the candidates come from the same search (with a
       50 / 24h new-finding circuit breaker to catch runaway loops).
     - Newer contributors (< 5 previously merged PRs): 10 new-finding merges / 24h.
  5. Squash-merges with atomic `sha` lock (with brief retry on HTTP 409 base-branch races),
     posts a PR comment with the live link (so GitHub emails
     the author), and calls the site's `/api/revalidate` (since GITHUB_TOKEN
     merges do not fire `on: push`).
"""
from __future__ import annotations

import datetime as dt
import json
import os
import random
import re
import ssl
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from typing import Any

from . import config
from .recheck import pass_is_current, rules_changed_at

try:
    import certifi
    SSL_CTX = ssl.create_default_context(cafile=certifi.where())
except ImportError:
    SSL_CTX = ssl.create_default_context()

DEX = config.load()
MAINTAINER_ASSOCS = {"OWNER", "MEMBER", "COLLABORATOR"}
# Lowercase GitHub logins explicitly exempted from the per-24h auto-merge cap
# (still subject to findings/** scope, file count, and account age guardrails).
RATE_LIMIT_WHITELIST = DEX.rate_limit_exempt
# Site root, e.g. https://example.org. Links and cache refreshes are skipped while it is unset.
SITE_URL = (os.environ.get("SITE_URL", "").strip() or DEX.site).rstrip("/")
NEW_ACCOUNT_AGE_DAYS = 7
ESTABLISHED_MIN_MERGED_PRS = 5
MAX_MERGES_PER_24H_BRAND_NEW = 3
MAX_MERGED_PRS_PER_24H_BRAND_NEW = 10
MAX_MERGES_PER_24H_NEW = 10
BATCH_NUDGE_THRESHOLD_24H = 10
MAX_MERGES_PER_24H_CIRCUIT_BREAKER = 50
# Posted by recheck.py for PRs whose own workflow run GitHub is holding.
CHECK_STATUS_CONTEXT = DEX.status_context
TRUSTED_STATUS_CREATOR = "github-actions[bot]"
MERGE_RETRY_DELAYS = (1.0, 2.0, 4.0, 7.0, 12.0)
TRANSIENT_405_PHRASES = (
    "base branch was modified",
    "try the merge again",
    "try again",
    "not mergeable",
    "mergeability",
    "merge is in progress",
    "head branch was modified",
)
MAX_PR_FILES = 100
FINDING_MD_RE = re.compile(r"^findings/([^/_][^/]*)\.md$")
FINDING_SUB_RE = re.compile(r"^findings/(?:assets|code)/([^/_][^/]*)/")
FOLLOWUP_MD_RE = re.compile(r"^findings/followups/([^/_][^/]*)/([^/_][^/]*)\.md$")
FOLLOWUP_ANY_RE = re.compile(r"^findings/followups/([^/_][^/]*)/")
PR_NUM_IN_COMMIT_RE = re.compile(r"(?:\(#(\d+)\)|Merge pull request #(\d+)\b)")


def note(msg: str) -> None:
    print(msg)
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a", encoding="utf-8") as f:
            f.write(msg + "\n")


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
        "User-Agent": f"{DEX.name}-auto-merge/1.0",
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


def find_pr_by_head_sha(repo: str, head_sha: str, token: str) -> dict[str, Any] | None:
    for page in range(1, 4):
        code, prs = gh_json("GET", f"/repos/{repo}/pulls?state=open&per_page=100&page={page}", token)
        if code != 200 or not isinstance(prs, list):
            return None
        for pr in prs:
            if isinstance(pr, dict) and str((pr.get("head") or {}).get("sha") or "") == head_sha:
                return pr
        if len(prs) < 100:
            break
    return None


def list_pr_files(repo: str, pr_number: int | str, token: str) -> list[dict[str, Any]]:
    files: list[dict[str, Any]] = []
    for page in range(1, 5):
        code, data = gh_json(
            "GET",
            f"/repos/{repo}/pulls/{pr_number}/files?per_page=100&page={page}",
            token,
        )
        if code != 200 or not isinstance(data, list):
            raise RuntimeError(f"Failed to list PR files (HTTP {code})")
        files.extend(data)
        if len(data) < 100:
            break
    return files


def extract_finding_slugs(files: list[dict[str, Any]]) -> list[str]:
    slugs: list[str] = []
    seen: set[str] = set()
    for f in files:
        fn = str(f.get("filename") or "")
        m = FINDING_MD_RE.match(fn)
        if m and m.group(1) not in seen:
            seen.add(m.group(1))
            slugs.append(m.group(1))
    return slugs


def extract_followup_links(files: list[dict[str, Any]]) -> list[tuple[str, str]]:
    links: list[tuple[str, str]] = []
    seen: set[tuple[str, str]] = set()
    for f in files:
        fn = str(f.get("filename") or "")
        m = FOLLOWUP_MD_RE.match(fn)
        if m:
            key = (m.group(1), m.group(2))
            if key not in seen:
                seen.add(key)
                links.append(key)
    return links


def post_pr_comment(
    repo: str,
    pr_number: int | str,
    token: str,
    body: str,
    dedup_marker: str | None = None,
) -> None:
    if dedup_marker:
        ccode, comments = gh_json("GET", f"/repos/{repo}/issues/{pr_number}/comments?per_page=50", token)
        if ccode == 200 and isinstance(comments, list):
            for c in comments:
                if isinstance(c, dict) and dedup_marker in str(c.get("body") or ""):
                    return
    code, res = gh_json(
        "POST",
        f"/repos/{repo}/issues/{pr_number}/comments",
        token,
        payload={"body": body},
    )
    if code not in (200, 201):
        err = res.get("message") if isinstance(res, dict) else str(res)
        note(f"- Warning: could not post PR comment (HTTP {code}: {err}).")


def extract_affected_slugs(files: list[dict[str, Any]]) -> list[str]:
    """Return all finding/parent slugs affected by this PR, prioritizing follow-up parents first."""
    followup_parents: list[str] = []
    finding_slugs: list[str] = []
    seen: set[str] = set()
    for f in files:
        fn = str(f.get("filename") or "")
        mfu = FOLLOWUP_ANY_RE.match(fn)
        if mfu and mfu.group(1) not in seen:
            seen.add(mfu.group(1))
            followup_parents.append(mfu.group(1))
            continue
        mf = FINDING_MD_RE.match(fn) or FINDING_SUB_RE.match(fn)
        if mf and mf.group(1) not in seen:
            seen.add(mf.group(1))
            finding_slugs.append(mf.group(1))
    return followup_parents + finding_slugs


def write_github_output(values: dict[str, str]) -> None:
    out_path = os.environ.get("GITHUB_OUTPUT")
    if not out_path:
        return
    with open(out_path, "a", encoding="utf-8") as fh:
        for k, v in values.items():
            fh.write(f"{k}={v}\n")


def revalidate_site(
    secret: str,
    slugs: list[str] | None = None,
    authors: list[str] | None = None,
    sha: str | None = None,
) -> None:
    if not secret or not SITE_URL:
        note("- Site refresh skipped (no site or no refresh secret is set).")
        return
    payload: dict[str, Any] = {}
    if slugs:
        payload["slugs"] = slugs
    if authors:
        payload["authors"] = authors
    if sha and re.fullmatch(r"[0-9a-fA-F]{40}", sha):
        payload["sha"] = sha
    req = urllib.request.Request(
        f"{SITE_URL}/api/revalidate",
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {secret}",
            "Content-Type": "application/json",
            "User-Agent": f"{DEX.name}-auto-merge/1.0",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=15, context=SSL_CTX) as resp:
            detail = f" ({len(slugs)} slug(s))" if slugs else ""
            note(f"- Triggered site cache refresh{detail} (HTTP {resp.status}).")
    except Exception as exc:
        note(f"- Warning: site refresh failed ({exc}).")


def is_followup_or_update_pr(files: list[dict[str, Any]]) -> bool:
    """Return True when the PR only posts follow-ups or updates existing findings (no newly added findings/<slug>.md)."""
    if not files:
        return False
    all_followups = all(
        str(f.get("filename") or "").startswith("findings/followups/")
        for f in files
    )
    if all_followups:
        return True
    adds_new_finding = any(
        FINDING_MD_RE.match(str(f.get("filename") or ""))
        and str(f.get("status") or "").lower() == "added"
        for f in files
    )
    return not adds_new_finding


def count_author_merged_prs(repo: str, pr_author: str, token: str, since_iso: str | None = None) -> int | None:
    terms = [f"repo:{repo}", "is:pr", "is:merged", f"author:{pr_author}"]
    if since_iso:
        terms.append(f"merged:>{since_iso}")
    q = urllib.parse.quote(" ".join(terms))
    scode, search_res = gh_json("GET", f"/search/issues?q={q}&per_page=1", token)
    if scode == 200 and isinstance(search_res, dict):
        return int(search_res.get("total_count") or 0)
    return None


def index_recent_pr_new_findings_from_git(since_iso: str) -> dict[int, bool]:
    """Map PR number -> True iff its commit in local git added a top-level findings/<slug>.md.

    Follow-ups (`findings/followups/**`) and updates/modifications to existing findings map to False.
    """
    repo_root = str(config.SCRIPTS.parent)
    try:
        since_dt = dt.datetime.fromisoformat(since_iso.replace("Z", "+00:00")) - dt.timedelta(hours=2)
        git_since = since_dt.strftime("%Y-%m-%dT%H:%M:%SZ")
    except Exception:
        git_since = since_iso
    try:
        proc = subprocess.run(
            [
                "git",
                "log",
                f"--since={git_since}",
                "--format=COMMIT %s",
                "--name-status",
                "--",
                "findings/",
            ],
            cwd=repo_root,
            capture_output=True,
            text=True,
            timeout=15,
            check=True,
        )
    except Exception:
        return {}

    pr_adds_new: dict[int, bool] = {}
    cur_pr: int | None = None
    for raw_line in proc.stdout.splitlines():
        line = raw_line.strip()
        if not line:
            continue
        if line.startswith("COMMIT "):
            cur_pr = None
            m = PR_NUM_IN_COMMIT_RE.search(line[7:])
            if m:
                cur_pr = int(m.group(1) or m.group(2))
                pr_adds_new.setdefault(cur_pr, False)
            continue
        if cur_pr is None:
            continue
        parts = line.split("\t")
        if len(parts) >= 2 and parts[0].startswith("A") and FINDING_MD_RE.match(parts[1]):
            pr_adds_new[cur_pr] = True
    return pr_adds_new


def count_author_recent_new_finding_merges(
    repo: str,
    pr_author: str,
    token: str,
    since_iso: str,
) -> int | None:
    """Count merged PRs by `pr_author` since `since_iso` that added a NEW top-level finding.

    Follow-ups (`findings/followups/**`) and updates to existing findings are excluded so
    contributing follow-ups never eats into a contributor's daily new-finding quota.
    """
    terms = [f"repo:{repo}", "is:pr", "is:merged", f"author:{pr_author}", f"merged:>{since_iso}"]
    q = urllib.parse.quote(" ".join(terms))

    pr_numbers: list[int] = []
    total_count: int | None = None
    for page in range(1, 4):
        scode, search_res = gh_json("GET", f"/search/issues?q={q}&per_page=100&page={page}", token)
        if scode != 200 or not isinstance(search_res, dict):
            return None if page == 1 else len(pr_numbers)
        if total_count is None:
            total_count = int(search_res.get("total_count") or 0)
            # Fast path: below every threshold even if 100% were new findings.
            if total_count < min(BATCH_NUDGE_THRESHOLD_24H, MAX_MERGES_PER_24H_NEW):
                return total_count
        items = search_res.get("items")
        if not isinstance(items, list) or not items:
            break
        for item in items:
            if isinstance(item, dict) and isinstance(item.get("number"), int):
                pr_numbers.append(item["number"])
        if len(items) < 100:
            break

    git_index = index_recent_pr_new_findings_from_git(since_iso)
    new_finding_count = 0
    for pr_num in pr_numbers:
        if pr_num in git_index:
            if git_index[pr_num]:
                new_finding_count += 1
            continue
        try:
            pr_files = list_pr_files(repo, pr_num, token)
            if not is_followup_or_update_pr(pr_files):
                new_finding_count += 1
        except Exception:
            # Fail open on transient API error rather than falsely counting a follow-up.
            continue
    return new_finding_count


def is_new_account(pr_author: str, token: str) -> bool:
    code, user = gh_json("GET", f"/users/{urllib.parse.quote(pr_author)}", token)
    if code != 200 or not isinstance(user, dict) or not user.get("created_at"):
        return True
    created_at = dt.datetime.fromisoformat(str(user["created_at"]).replace("Z", "+00:00"))
    return dt.datetime.now(dt.timezone.utc) - created_at < dt.timedelta(days=NEW_ACCOUNT_AGE_DAYS)


def recent_merges_live(repo: str, pr_author: str, token: str, since: dt.datetime) -> tuple[int, int] | None:
    """Count `(merged PRs, new-finding PRs)` by `pr_author` since `since`, or None if unknown.

    Reads the PR list, not search: the search index lags, so a burst of PRs would pass the cap.
    """
    merged = new_findings = 0
    for page in range(1, 11):
        code, prs = gh_json(
            "GET", f"/repos/{repo}/pulls?state=closed&sort=updated&direction=desc&per_page=100&page={page}", token
        )
        if code != 200 or not isinstance(prs, list):
            return None
        for pr in prs:
            if dt.datetime.fromisoformat(pr["updated_at"].replace("Z", "+00:00")) < since:
                return merged, new_findings
            if str((pr.get("user") or {}).get("login") or "").lower() != pr_author.lower() or not pr.get("merged_at"):
                continue
            if dt.datetime.fromisoformat(pr["merged_at"].replace("Z", "+00:00")) < since:
                continue
            merged += 1
            if not is_followup_or_update_pr(list_pr_files(repo, pr["number"], token)):
                new_findings += 1
        if len(prs) < 100:
            return merged, new_findings
    return None


def process_pr(
    repo: str,
    pr: dict[str, Any],
    head_sha: str,
    token: str,
    revalidate_secret: str,
) -> tuple[bool, list[str], list[str], str]:
    """Verify guardrails and squash-merge a single passing PR.

    Returns `(merged, affected_slugs, affected_authors, merge_sha)`.
    """
    pr_number = pr.get("number")
    pr_author = str((pr.get("user") or {}).get("login") or "").strip()
    author_assoc = str(pr.get("author_association") or "NONE").strip().upper()
    is_maintainer = author_assoc in MAINTAINER_ASSOCS

    if pr.get("state") != "open":
        note(f"Auto-merge skipped: PR #{pr_number} is no longer open.")
        return False, [], [], ""
    if pr.get("draft"):
        note(f"Auto-merge skipped: PR #{pr_number} is a draft.")
        return False, [], [], ""

    # 2. Verify PR file scope via GitHub API (defense in depth — prevents workflow tampering)
    files = list_pr_files(repo, pr_number, token)
    if not files:
        note(f"Auto-merge skipped: PR #{pr_number} has no changed files.")
        return False, [], [], ""
    slugs = extract_finding_slugs(files)
    followups = extract_followup_links(files)
    preview_line = f" Live preview: {SITE_URL}/pr/{pr_number}" if SITE_URL else ""

    bad_paths = [
        str(f.get("filename") or "")
        for f in files
        if not str(f.get("filename") or "").startswith("findings/")
        or str(f.get("filename") or "")
        in (
            "findings/_template.md",
            "findings/followups/_template.md",
            "findings/_timestamps.json",
            *DEX.protected_files,
        )
    ]
    if bad_paths:
        note(
            f"Auto-merge held for maintainer review on PR #{pr_number}: "
            f"touches non-finding path(s): `{', '.join(bad_paths[:5])}`."
        )
        return False, [], [], ""

    if not is_maintainer:
        if len(files) > MAX_PR_FILES:
            reason = f"PR touches {len(files)} files (auto-merge limit: {MAX_PR_FILES})"
            note(f"Auto-merge held for maintainer review on PR #{pr_number}: {reason}.")
            post_pr_comment(
                repo,
                pr_number,
                token,
                f"All automated checks passed.{preview_line}\n\n"
                f"Auto-merge is held for a quick maintainer review ({reason}).",
                dedup_marker="Auto-merge is held",
            )
            return False, [], [], ""

        total_merged = count_author_merged_prs(repo, pr_author, token)
        is_established = pr_author.lower() in RATE_LIMIT_WHITELIST or (
            total_merged is not None and total_merged >= ESTABLISHED_MIN_MERGED_PRS
        )
        since = dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=24)

        # 3. Tighter daily caps for brand-new accounts. An unknown age counts as brand new.
        if not is_established and is_new_account(pr_author, token):
            recent = recent_merges_live(repo, pr_author, token, since)
            if recent is None:
                note(f"Auto-merge held on PR #{pr_number}: could not count recent merges by `@{pr_author}`.")
                return False, [], [], ""
            merged_24h, new_findings_24h = recent
            reason = None
            if merged_24h >= MAX_MERGED_PRS_PER_24H_BRAND_NEW:
                reason = f"new accounts can auto-merge {MAX_MERGED_PRS_PER_24H_BRAND_NEW} PRs per 24h"
            elif not is_followup_or_update_pr(files) and new_findings_24h >= MAX_MERGES_PER_24H_BRAND_NEW:
                reason = f"new accounts can auto-merge {MAX_MERGES_PER_24H_BRAND_NEW} new findings per 24h"
            if reason:
                note(f"Auto-merge held for maintainer review on PR #{pr_number}: `@{pr_author}` ({reason}).")
                post_pr_comment(
                    repo,
                    pr_number,
                    token,
                    f"All automated checks passed.{preview_line}\n\n"
                    f"Auto-merge is held for a quick maintainer review ({reason}).",
                    dedup_marker="Auto-merge is held",
                )
                return False, [], [], ""

        # 4. Daily per-author guardrails & soft batching nudge (follow-ups & updates are exempt)
        batch_nudge: str | None = None
        if not is_followup_or_update_pr(files):
            daily_cap = (
                MAX_MERGES_PER_24H_CIRCUIT_BREAKER if is_established else MAX_MERGES_PER_24H_NEW
            )
            since_iso = since.strftime("%Y-%m-%dT%H:%M:%SZ")
            recent_merges = count_author_recent_new_finding_merges(repo, pr_author, token, since_iso)
            if recent_merges is not None and recent_merges >= daily_cap:
                reason = f"`@{pr_author}` reached the {daily_cap}/24h new-finding auto-merge safety limit (follow-ups are exempt)"
                note(f"Auto-merge held for maintainer review on PR #{pr_number}: {reason}.")
                post_pr_comment(
                    repo,
                    pr_number,
                    token,
                    f"All automated checks passed.{preview_line}\n\n"
                    f"Auto-merge is held for a quick maintainer review ({reason}).",
                    dedup_marker="Auto-merge is held",
                )
                return False, [], [], ""
            if (
                is_established
                and recent_merges is not None
                and recent_merges >= BATCH_NUDGE_THRESHOLD_24H
            ):
                batch_nudge = (
                    f"> **Batching tip (non-blocking):** `@{pr_author}` has published "
                    f"{recent_merges + 1} findings in the last 24h. If these are related "
                    f"candidates from the same search or survey, consider bundling them into "
                    f"one batch finding (`batch_count: <N>`) with a catalog table under "
                    f"`reproduce.files`. Standalone pages are always welcome when each object "
                    f"merits its own write-up — this PR still auto-merged normally."
                )
    else:
        batch_nudge = None

    # 5. Atomic squash merge locked to the exact checked commit SHA.
    # Retry with jitter on concurrent base-branch races (HTTP 405 "Base branch was modified",
    # HTTP 409, or transient 5xx), nudging GET /pulls/{n} so GitHub recalculates mergeability.
    mcode: int = 0
    mres: Any = {}
    for attempt in range(len(MERGE_RETRY_DELAYS) + 1):
        mcode, mres = gh_json(
            "PUT",
            f"/repos/{repo}/pulls/{pr_number}/merge",
            token,
            payload={
                "merge_method": "squash",
                "sha": head_sha,
            },
        )
        if mcode == 200 and isinstance(mres, dict) and mres.get("merged"):
            break
        err_lower = str(mres.get("message") if isinstance(mres, dict) else mres).lower()
        retryable = (
            mcode == 409
            or mcode >= 500
            or (mcode == 405 and any(p in err_lower for p in TRANSIENT_405_PHRASES))
        )
        if retryable and attempt < len(MERGE_RETRY_DELAYS):
            delay = MERGE_RETRY_DELAYS[attempt] + random.uniform(0.15, 0.85)
            note(
                f"- Merge race on PR #{pr_number} (HTTP {mcode}: {err_lower[:80]}); "
                f"retrying in {delay:.1f}s..."
            )
            time.sleep(delay)
            # Nudge GitHub to recompute mergeability against the updated base branch.
            pcode, refreshed = gh_json("GET", f"/repos/{repo}/pulls/{pr_number}", token)
            if pcode == 200 and isinstance(refreshed, dict):
                if refreshed.get("state") != "open":
                    note(f"- PR #{pr_number} is no longer open; stopping retries.")
                    return False, [], [], ""
                if str((refreshed.get("head") or {}).get("sha") or "") != head_sha:
                    note(f"- PR #{pr_number} head commit changed during retry; stopping.")
                    return False, [], [], ""
            continue
        break

    if mcode == 200 and isinstance(mres, dict) and mres.get("merged"):
        merge_sha = str(mres.get("sha") or "").strip()
        affected_slugs = extract_affected_slugs(files)
        affected_authors = [pr_author] if pr_author else []
        note(f"### Auto-merged PR #{pr_number}")
        note(f"- Squash-merged commit `{merge_sha[:8]}` after all checks passed.")
        revalidate_site(
            revalidate_secret,
            slugs=affected_slugs,
            authors=affected_authors,
            sha=merge_sha,
        )

        paths = [f"/{s}" for s in slugs] + [f"/{p}#followup-{fs}" for p, fs in followups]
        if SITE_URL and paths:
            comment_body = "Published:\n" + "\n".join(f"- {SITE_URL}{path}" for path in paths)
        else:
            comment_body = "Merged."
        comment_body += "\n\nOpen a PR from this GitHub account at any time to update or withdraw your entry."
        if DEX.merged_note:
            comment_body += f"\n\n{DEX.merged_note}"
        if batch_nudge:
            comment_body += f"\n\n{batch_nudge}"
        post_pr_comment(repo, pr_number, token, comment_body)
        return True, affected_slugs, affected_authors, merge_sha

    err_msg = mres.get("message") if isinstance(mres, dict) else str(mres)
    note(f"Auto-merge skipped on PR #{pr_number} (HTTP {mcode}): {err_msg}")
    return False, [], [], ""


def pr_check_passed(repo: str, head_sha: str, token: str, rules_at: dt.datetime | None) -> bool:
    """Return True if `head_sha` passed: our bot's commit status decides, else the latest `check` run.

    A pass from before `rules_at` does not count. `check-unchecked-prs` checks those PRs again.
    """
    code, statuses = gh_json("GET", f"/repos/{repo}/commits/{head_sha}/statuses?per_page=100", token)
    if code != 200 or not isinstance(statuses, list):
        return False
    for s in statuses:  # newest first
        if s.get("context") == CHECK_STATUS_CONTEXT and (s.get("creator") or {}).get("login") == TRUSTED_STATUS_CREATOR:
            return s.get("state") == "success" and pass_is_current(s.get("created_at"), rules_at)

    code, data = gh_json(
        "GET",
        f"/repos/{repo}/commits/{head_sha}/check-runs?check_name=check&per_page=20",
        token,
    )
    if code != 200 or not isinstance(data, dict):
        return False
    runs = data.get("check_runs")
    if not isinstance(runs, list) or not runs:
        return False
    # Pick the newest check run by id/completed_at.
    runs_sorted = sorted(
        (r for r in runs if isinstance(r, dict)),
        key=lambda r: (str(r.get("completed_at") or ""), int(r.get("id") or 0)),
        reverse=True,
    )
    latest = runs_sorted[0]
    return (
        latest.get("status") == "completed"
        and latest.get("conclusion") == "success"
        and pass_is_current(latest.get("completed_at"), rules_at)
    )


def list_open_passing_prs_graphql(repo: str, token: str, limit: int = DEX.sweep_prs) -> list[int]:
    """Return PR numbers of recently updated open non-draft PRs whose latest commit checks succeeded (single real-time GraphQL call)."""
    if "/" not in repo:
        return []
    owner, name = repo.split("/", 1)
    query = """
      query OpenPassingPRs($owner: String!, $name: String!, $limit: Int!) {
        repository(owner: $owner, name: $name) {
          pullRequests(states: OPEN, first: $limit, orderBy: {field: UPDATED_AT, direction: DESC}) {
            nodes {
              number
              isDraft
              commits(last: 1) {
                nodes {
                  commit {
                    statusCheckRollup {
                      state
                    }
                  }
                }
              }
            }
          }
        }
      }
    """
    code, res = gh_json(
        "POST",
        "/graphql",
        token,
        payload={"query": query, "variables": {"owner": owner, "name": name, "limit": limit}},
    )
    if code != 200 or not isinstance(res, dict):
        return []
    nodes = (
        ((res.get("data") or {}).get("repository") or {})
        .get("pullRequests", {})
        .get("nodes")
    )
    if not isinstance(nodes, list):
        return []
    pr_nums: list[int] = []
    for node in nodes:
        if not isinstance(node, dict) or node.get("isDraft"):
            continue
        commits = (node.get("commits") or {}).get("nodes") or []
        state = (
            ((commits[0].get("commit") or {}).get("statusCheckRollup") or {}).get("state")
            if commits and isinstance(commits[0], dict)
            else None
        )
        if state == "SUCCESS" and isinstance(node.get("number"), int):
            pr_nums.append(node["number"])
    return pr_nums


def sweep_open_passing_prs(
    repo: str,
    token: str,
    revalidate_secret: str,
    max_merges: int = DEX.sweep_merges,
) -> int:
    """Fast real-time catch-up sweep via single GraphQL query (zero search-index lag)."""
    all_slugs: list[str] = []
    all_authors: list[str] = []
    last_sha = ""
    merged_count = 0

    pr_nums = list_open_passing_prs_graphql(repo, token)
    rules_at = rules_changed_at(repo, token, gh_json) if pr_nums else None
    for pr_num in pr_nums:
        if merged_count >= max_merges:
            break
        pcode, pr = gh_json("GET", f"/repos/{repo}/pulls/{pr_num}", token)
        if pcode != 200 or not isinstance(pr, dict) or pr.get("state") != "open" or pr.get("draft"):
            continue
        head_sha = str((pr.get("head") or {}).get("sha") or "").strip()
        if not head_sha or not pr_check_passed(repo, head_sha, token, rules_at):
            continue
        merged, slugs, authors, msha = process_pr(
            repo, pr, head_sha, token, revalidate_secret
        )
        if merged:
            merged_count += 1
            last_sha = msha
            for s in slugs:
                if s not in all_slugs:
                    all_slugs.append(s)
            for a in authors:
                if a not in all_authors:
                    all_authors.append(a)

    if merged_count > 0:
        write_github_output(
            {
                "merged": "true",
                "merge_sha": last_sha,
                "slugs_json": json.dumps(all_slugs),
                "authors_json": json.dumps(all_authors),
            }
        )
    note(f"Sweep complete: checked {len(pr_nums)} real-time passing PR(s), merged {merged_count}.")
    return 0


def main() -> int:
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    repo = os.environ.get("REPO_FULL", DEX.repo).strip()
    revalidate_secret = os.environ.get("REVALIDATE_SECRET", "").strip()

    if not token:
        note("Auto-merge skipped: missing GITHUB_TOKEN.")
        return 0

    if "--sweep-open" in sys.argv[1:]:
        return sweep_open_passing_prs(repo, token, revalidate_secret)

    head_sha = (
        os.environ.get("WORKFLOW_RUN_HEAD_SHA") or os.environ.get("PR_HEAD_SHA") or ""
    ).strip()
    if not head_sha:
        note("Auto-merge skipped: missing head SHA.")
        return 0

    pr = find_pr_by_head_sha(repo, head_sha, token)
    if not pr:
        note(f"Auto-merge skipped: no open PR found for commit `{head_sha[:8]}`.")
        return 0

    merged, affected_slugs, affected_authors, merge_sha = process_pr(
        repo, pr, head_sha, token, revalidate_secret
    )
    if merged:
        write_github_output(
            {
                "merged": "true",
                "merge_sha": merge_sha,
                "slugs_json": json.dumps(affected_slugs),
                "authors_json": json.dumps(affected_authors),
            }
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
