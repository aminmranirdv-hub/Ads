"""Publish rendered episodes to your own accounts through each platform's official API.

Nothing is posted unless you pass --yes. Without it, the command prints exactly what it
would send (dry run). Tokens are read from environment variables / the git-ignored .env —
never from this file, data/accounts.json, logs or Git.

Accounts live in data/accounts.json (no secrets, only ids and the NAME of the env var
holding each token). See PUBLISHING.md for the one-time developer-app setup per platform.

Endpoints used (official, documented):
  Facebook Page Reels  graph.facebook.com/{ver}/{page_id}/video_reels  (+ rupload.facebook.com)
  Instagram Reels      graph.facebook.com/{ver}/{ig_user_id}/media (+ /media_publish, resumable upload)
  YouTube              www.googleapis.com/upload/youtube/v3/videos (resumable)
  TikTok               open.tiktokapis.com/v2/post/publish/video/init/
"""
from __future__ import annotations

import json
import os
import time
from datetime import datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

import requests

from . import config

GRAPH = "https://graph.facebook.com/v21.0"
RUPLOAD = "https://rupload.facebook.com"
ACCOUNTS_FILE = config.DATA_DIR / "accounts.json"
LOG_FILE = config.OUTPUT_DIR / "publish_log.jsonl"
PLATFORMS = ("facebook", "instagram", "youtube", "tiktok")


class PublishError(RuntimeError):
    pass


# ---------------------------------------------------------------- helpers
def load_accounts() -> list[dict]:
    if not ACCOUNTS_FILE.exists():
        return []
    return json.loads(ACCOUNTS_FILE.read_text())


def select_accounts(targets: list[str]) -> list[dict]:
    """targets: platform names ("facebook") or account names ("rulezero_fb"); "all" = every enabled account."""
    accts = [a for a in load_accounts() if a.get("enabled", True)]
    if targets == ["all"]:
        return accts
    picked = [a for a in accts if a["name"] in targets or a["platform"] in targets]
    unknown = [t for t in targets if t not in {a["name"] for a in accts} | {a["platform"] for a in accts}]
    if unknown:
        raise PublishError(f"no enabled account or platform named {unknown} in {ACCOUNTS_FILE.name}")
    return picked


def token(acct: dict, key: str = "token_env") -> str:
    env = acct.get(key)
    val = os.environ.get(env or "")
    if not val:
        raise PublishError(f"{acct['name']}: env var {env!r} is not set (put it in .env — never in Git)")
    return val


def parse_when(at: str | None, tz: str = "Europe/Paris") -> datetime | None:
    """'2026-12-22 22:00' (Paris unless tz given) or ISO with offset. None = now."""
    if not at:
        return None
    try:
        dt = datetime.fromisoformat(at)
    except ValueError as e:
        raise PublishError(f"bad --at {at!r}; use 'YYYY-MM-DD HH:MM'") from e
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=ZoneInfo(tz))
    if dt <= datetime.now(timezone.utc):
        raise PublishError(f"--at {at} is in the past")
    return dt


def _check(r: requests.Response, what: str) -> dict:
    try:
        body = r.json()
    except ValueError:
        body = {"raw": r.text[:500]}
    err = body.get("error") if isinstance(body, dict) else None
    if r.status_code >= 400 or (isinstance(err, dict) and err.get("code") not in (None, "ok")):
        raise PublishError(f"{what} failed ({r.status_code}): {json.dumps(body)[:500]}")
    return body


def _meta_headers(acct) -> dict:
    return {"Authorization": f"Bearer {token(acct)}"}


def log(entry: dict) -> None:
    LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
    entry = {"ts": datetime.now(timezone.utc).isoformat(), **entry}
    with LOG_FILE.open("a") as f:
        f.write(json.dumps(entry) + "\n")


# ---------------------------------------------------------------- platforms
GRAPH_VIDEO = "https://graph-video.facebook.com/v21.0"


def _page_token(acct) -> str:
    """Fetch the Page token at run time from the stored user/system-user token (never stored or logged)."""
    r = _check(requests.get(f"{GRAPH}/{acct['page_id']}", params={"fields": "access_token"},
                            headers=_meta_headers(acct), timeout=30), "FB page token")
    if not r.get("access_token"):
        raise PublishError("token has no access to this Page — regrant the Page to the app/system user")
    return r["access_token"]


def facebook(acct, video: Path, meta: dict, when):
    page, pt = acct["page_id"], _page_token(acct)
    data = {"access_token": pt, "title": meta["episode_title"],
            "description": meta["facebook_reels"]["caption"] + "\n\n" + " ".join(meta["hashtags"])}
    if when:
        data.update(published="false", scheduled_publish_time=str(int(when.timestamp())))
    with video.open("rb") as f:
        v = _check(requests.post(f"{GRAPH_VIDEO}/{page}/videos", data=data, timeout=900,
                                 files={"source": (video.name, f, "video/mp4")}), "FB upload")
    return {"id": v["id"], "url": f"https://www.facebook.com/{page}/videos/{v['id']}"}


def _public_video_url(acct, video: Path, pt: str) -> str:
    """Instagram fetches the file from a URL: upload it to the Page unpublished and use Facebook's CDN link."""
    with video.open("rb") as f:
        v = _check(requests.post(f"{GRAPH_VIDEO}/{acct['page_id']}/videos", timeout=900,
                                 data={"access_token": pt, "published": "false", "no_story": "true"},
                                 files={"source": (video.name, f, "video/mp4")}), "IG staging upload")
    for _ in range(60):
        src = requests.get(f"{GRAPH}/{v['id']}", params={"fields": "source", "access_token": pt}, timeout=30).json().get("source")
        if src:
            return src
        time.sleep(5)
    raise PublishError("staging video never got a source URL")


def instagram(acct, video: Path, meta: dict, when):
    if when:
        raise PublishError("Instagram API has no scheduling — run this command at the post time (or omit --at)")
    ig, pt = acct["ig_user_id"], _page_token(acct)
    url = _public_video_url(acct, video, pt)
    c = _check(requests.post(f"{GRAPH}/{ig}/media", timeout=60, data={
        "media_type": "REELS", "video_url": url, "caption": meta["instagram_reels"]["caption"],
        "share_to_feed": "true", "access_token": pt}), "IG container")
    cid = c["id"]
    for _ in range(60):
        st = _check(requests.get(f"{GRAPH}/{cid}", params={"fields": "status_code,status", "access_token": pt}, timeout=30), "IG status")
        if st.get("status_code") == "FINISHED":
            break
        if st.get("status_code") == "ERROR":
            raise PublishError(f"IG processing error: {st}")
        time.sleep(5)
    else:
        raise PublishError("IG processing timed out (5 min)")
    p = _check(requests.post(f"{GRAPH}/{ig}/media_publish", data={"creation_id": cid, "access_token": pt}, timeout=60), "IG publish")
    return {"id": p["id"]}


def check(acct) -> str:
    """Cheap token health check before a batch."""
    if acct["platform"] in ("facebook", "instagram"):
        r = requests.get(f"{GRAPH}/{acct['page_id']}", params={"fields": "name", "access_token": _page_token(acct)}, timeout=30).json()
        return "ok" if "name" in r else f"FAIL {r.get('error', {}).get('message', r)}"
    return "not checked"


def _google_access_token(acct) -> str:
    r = requests.post("https://oauth2.googleapis.com/token", timeout=30, data={
        "client_id": token(acct, "client_id_env"), "client_secret": token(acct, "client_secret_env"),
        "refresh_token": token(acct, "token_env"), "grant_type": "refresh_token"})
    return _check(r, "Google token")["access_token"]


def youtube(acct, video: Path, meta: dict, when):
    at = _google_access_token(acct)
    yt = meta["youtube_shorts"]
    status = {"privacyStatus": acct.get("privacy", "public"), "selfDeclaredMadeForKids": False,
              "containsSyntheticMedia": True}
    if when:
        status.update(privacyStatus="private", publishAt=when.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))
    body = {"snippet": {"title": yt["title"], "description": yt["description"] + "\n\n" + " ".join(meta["hashtags"]),
                        "tags": [t.lstrip("#") for t in meta["hashtags"]], "categoryId": "24"}, "status": status}
    r = requests.post("https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status",
                      json=body, timeout=60, headers={"Authorization": f"Bearer {at}", "X-Upload-Content-Type": "video/mp4",
                                                      "X-Upload-Content-Length": str(video.stat().st_size)})
    if r.status_code >= 400:
        _check(r, "YouTube init")
    with video.open("rb") as f:
        v = _check(requests.put(r.headers["Location"], data=f, timeout=900,
                                headers={"Authorization": f"Bearer {at}", "Content-Type": "video/mp4"}), "YouTube upload")
    return {"id": v["id"], "url": f"https://youtube.com/shorts/{v['id']}"}


def tiktok(acct, video: Path, meta: dict, when):
    if when:
        raise PublishError("TikTok API has no scheduling — run this command at the post time (or omit --at)")
    privacy = acct.get("privacy")
    if not privacy:
        raise PublishError("set \"privacy\" for this TikTok account in accounts.json (e.g. PUBLIC_TO_EVERYONE; "
                           "unaudited apps must use SELF_ONLY)")
    size = video.stat().st_size
    r = _check(requests.post("https://open.tiktokapis.com/v2/post/publish/video/init/", timeout=60,
                             headers={"Authorization": f"Bearer {token(acct)}", "Content-Type": "application/json; charset=UTF-8"},
                             json={"post_info": {"title": meta["tiktok"]["caption"], "privacy_level": privacy,
                                                 "disable_comment": False, "disable_duet": False, "disable_stitch": False,
                                                 "is_aigc": True},
                                   "source_info": {"source": "FILE_UPLOAD", "video_size": size, "chunk_size": size,
                                                   "total_chunk_count": 1}}), "TikTok init")
    data = r["data"]
    with video.open("rb") as f:
        up = requests.put(data["upload_url"], data=f, timeout=900,
                          headers={"Content-Type": "video/mp4", "Content-Range": f"bytes 0-{size - 1}/{size}"})
    if up.status_code >= 400:
        raise PublishError(f"TikTok upload failed ({up.status_code}): {up.text[:300]}")
    return {"id": data["publish_id"], "note": "TikTok processes in the background; check the app."}


HANDLERS = {"facebook": facebook, "instagram": instagram, "youtube": youtube, "tiktok": tiktok}


# ---------------------------------------------------------------- entry point
def publish(concept_id: str, video: Path, meta: dict, targets: list[str], at: str | None, yes: bool) -> list[dict]:
    if not video.exists():
        raise PublishError(f"{video} not found — run `python -m rulezero produce {concept_id}` first")
    when = parse_when(at)
    results = []
    for acct in select_accounts(targets):
        plan = {"episode": concept_id, "account": acct["name"], "platform": acct["platform"],
                "when": when.isoformat() if when else "now", "video": str(video)}
        if not yes:
            results.append({**plan, "status": "dry-run (add --yes to publish)"})
            continue
        try:
            out = HANDLERS[acct["platform"]](acct, video, meta, when)
            res = {**plan, "status": "scheduled" if when else "published", **out}
        except (PublishError, requests.RequestException, KeyError) as e:
            res = {**plan, "status": "failed", "error": str(e)}
        log(res)
        results.append(res)
    return results
