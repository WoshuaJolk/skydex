"""The notice that maintainers can put at the top of an entry, in its front matter:

    notice:
      label: "Disputed"            # one or two words
      text: "Two checks could not find this signal. See the follow-ups below."
      date: "2027-01-01"
      unlisted: true               # optional: keep the page, leave it out of lists
      hide_history: true           # optional: close old versions, for private or dangerous details

Editing an entry is always allowed and never needs a reason, because every version stays visible.
The one thing its author cannot do is change or remove a notice.
"""
from __future__ import annotations

from typing import Any

FIELDS = {"label", "text", "date", "unlisted", "hide_history"}


def notice_errors(slug: str, before: dict[str, Any] | None, after: dict[str, Any] | None, is_maintainer: bool) -> list[str]:
    """`before` and `after` are the front matter, or None if it could not be read."""
    if not is_maintainer:
        if before is not None and after is None:
            return [f"`{slug}`: the front matter cannot be read, so its notice cannot be checked. Fix the YAML."]
        if (before or {}).get("notice") != (after or {}).get("notice"):
            return [f"Only maintainers may add, change or remove the `notice` on `{slug}`. To answer one, post a follow-up or edit the rest of your entry."]
        return []
    notice = (after or {}).get("notice")
    if notice is None:
        return []
    if not isinstance(notice, dict) or set(notice) - FIELDS:
        return [f"`{slug}`: `notice` can have {', '.join(sorted(FIELDS))}"]
    errors = [f"`{slug}`: `notice.{key}` is missing" for key in ("label", "text", "date") if not str(notice.get(key) or "").strip()]
    if len(str(notice.get("label") or "")) > 24:
        errors.append(f"`{slug}`: `notice.label` is one or two words, up to 24 characters")
    if len(str(notice.get("text") or "")) > 600:
        errors.append(f"`{slug}`: `notice.text` is up to 600 characters")
    errors += [f"`{slug}`: `notice.{key}` is true or false" for key in ("unlisted", "hide_history") if not isinstance(notice.get(key, False), bool)]
    return errors
