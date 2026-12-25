"""Publish one approved JPEG post per JST date via Meta Unified Login."""
import argparse
import datetime as dt
import json
import os
from pathlib import Path
import re
import sys
import time
from urllib.error import HTTPError, URLError
from urllib.parse import quote, urlencode
from urllib.request import Request, build_opener, HTTPRedirectHandler, urlopen

ROOT = Path(__file__).resolve().parent / "posts"
BASE = "https://graph.facebook.com/v27.0"
JST = dt.timezone(dt.timedelta(hours=9))

class PublishError(Exception):
    pass

class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None

def load_queue(root):
    entries = json.loads((root / "queue.json").read_text(encoding="utf-8"))
    if not isinstance(entries, list):
        raise PublishError("Queue must be an array.")
    dates, captions = set(), set()
    for entry in entries:
        if not isinstance(entry, dict) or set(entry) != {"date", "image", "caption", "alt_text", "ai_generated", "approved"}:
            raise PublishError("Queue entry fields are invalid.")
        day = dt.date.fromisoformat(entry["date"])
        if day.isoformat() != entry["date"] or day in dates:
            raise PublishError("Duplicate or invalid date.")
        dates.add(day)
        caption = entry["caption"]
        if not isinstance(caption, str) or not caption.strip() or len(caption) > 2200 or caption in captions:
            raise PublishError("Caption must be unique and at most 2200 characters.")
        captions.add(caption)
        if not isinstance(entry["alt_text"], str) or not entry["alt_text"].strip():
            raise PublishError("Alt text required.")
        if type(entry["approved"]) is not bool or type(entry["ai_generated"]) is not bool:
            raise PublishError("Approval and AI flag must be booleans.")
        image = Path(entry["image"])
        if image.is_absolute() or ".." in image.parts or len(image.parts) < 2 or image.parts[0] != "images" or image.suffix.lower() not in (".jpg", ".jpeg"):
            raise PublishError("Image must be a JPEG in posts/images.")
        path = root / image
        if not path.is_file() or not path.resolve().is_relative_to(root.resolve()) or path.stat().st_size > 8_000_000:
            raise PublishError("JPEG missing, outside queue, or too large.")
        with path.open("rb") as f:
            if f.read(3) != b"\xff\xd8\xff":
                raise PublishError("Invalid JPEG signature.")
    return entries

def request(token, path, method="GET", params=None):
    if not re.fullmatch(r"/[a-zA-Z0-9_]+(?:/[a-zA-Z0-9_]+)?", path):
        raise PublishError("Invalid API path.")
    params = params or {}
    url = BASE + path
    data = None
    headers = {"Authorization": "Bearer " + token}
    if method == "GET":
        if params:
            url += "?" + urlencode(params)
    else:
        data = json.dumps(params).encode("utf-8")
        headers["Content-Type"] = "application/json"
    try:
        with build_opener(NoRedirect()).open(Request(url, data=data, headers=headers, method=method), timeout=30) as response:
            return json.load(response)
    except HTTPError as exc:
        try:
            err = json.load(exc).get("error", {})
            code, subcode = err.get("code"), err.get("error_subcode")
        except (ValueError, AttributeError):
            code, subcode = None, None
        # Never print the response, token, URL, identifiers or caption.
        raise PublishError(f"Meta HTTP {exc.code}; code={code if isinstance(code, int) else '?'} subcode={subcode if isinstance(subcode, int) else '?'}") from None
    except (URLError, TimeoutError, ValueError):
        raise PublishError("Meta request failed or response unknown; verify manually before retrying.") from None

def account_id(token, expected):
    data = request(token, "/me/assigned_instagram_accounts", params={"fields":"id", "limit":100})
    ids = [str(x.get("id", "")) for x in data.get("data", [])]
    if not ids:
        raise PublishError("No assigned Instagram account returned. Review token/permissions.")
    if not expected:
        print(f"Token accepted; {len(ids)} account(s) available. Set INSTAGRAM_ACCOUNT_ID to pin the target.")
        return None
    if not expected.isdigit() or expected not in ids:
        raise PublishError("Configured account ID is not assigned to this token.")
    print("Token and configured target account verified.")
    return expected

def image_url(entry, sha):
    if not re.fullmatch(r"[0-9a-f]{40}", sha):
        raise PublishError("Expected immutable commit SHA.")
    path = "ai-business/projects/instagram/posts/" + entry["image"]
    return "https://raw.githubusercontent.com/shokiogawa/company/" + sha + "/" + quote(path, safe="/")

def choose(entries, today):
    return next((e for e in entries if e["date"] == today.isoformat() and e["approved"]), None)

def publish(token, target, entry, sha):
    # Compare before creating anything. No blind retry on uncertain publication.
    recent = request(token, f"/{target}/media", params={"fields":"caption,timestamp", "limit":100})
    if not isinstance(recent.get("data"), list):
        raise PublishError("Recent media response not confirmed; publication blocked.")
    if any(item.get("caption") == entry["caption"] for item in recent["data"]):
        print("Matching caption already published; skipped.")
        return
    url = image_url(entry, sha)
    try:
        with urlopen(Request(url, headers={"User-Agent":"company-instagram-publisher"}), timeout=30) as response:
            if response.read(3) != b"\xff\xd8\xff":
                raise PublishError("Public image is not a JPEG.")
    except (URLError, TimeoutError):
        raise PublishError("Public image unavailable.") from None
    params = {"image_url":url, "caption":entry["caption"], "alt_text":entry["alt_text"]}
    if entry["ai_generated"]:
        params["is_ai_generated"] = True
    container = str(request(token, f"/{target}/media", "POST", params).get("id", ""))
    if not container.isdigit():
        raise PublishError("Container not confirmed.")
    # Single images may take time to process. Bounded read-only status polling.
    for attempt in range(5):
        state = request(token, f"/{container}", params={"fields":"status_code"}).get("status_code")
        if state == "FINISHED":
            break
        if state != "IN_PROGRESS" or attempt == 4:
            raise PublishError("Container not ready; publication not attempted.")
        time.sleep(60)
    result = request(token, f"/{target}/media_publish", "POST", {"creation_id":container})
    if not str(result.get("id", "")).isdigit():
        raise PublishError("Publication response unknown; verify Instagram manually before retrying.")
    print("Instagram publication confirmed.")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=("check", "verify", "preview", "publish"))
    args = ap.parse_args()
    entries = load_queue(ROOT)
    if args.mode == "check":
        print("Queue validated.")
        return
    token = os.environ.get("INSTAGRAM_ACCESS_TOKEN", "")
    if not token:
        raise PublishError("INSTAGRAM_ACCESS_TOKEN is missing.")
    target = account_id(token, os.environ.get("INSTAGRAM_ACCOUNT_ID", ""))
    if args.mode == "verify":
        return
    if not target:
        raise PublishError("Set INSTAGRAM_ACCOUNT_ID before preview or publishing.")
    entry = choose(entries, dt.datetime.now(JST).date())
    if entry is None:
        print("No approved post for today (JST).")
        return
    sha = os.environ.get("GITHUB_SHA", "")
    image_url(entry, sha)
    if args.mode == "preview":
        print("Today's approved post and target validated. No publication.")
        return
    if os.environ.get("GITHUB_REF") != "refs/heads/main":
        raise PublishError("Publication is only allowed on main.")
    publish(token, target, entry, sha)

if __name__ == "__main__":
    try:
        main()
    except (PublishError, OSError, ValueError, TypeError, KeyError) as exc:
        # Validation exceptions can contain content, so print only controlled messages.
        print(str(exc) if isinstance(exc, PublishError) else "Invalid queue or request data.", file=sys.stderr)
        sys.exit(1)
