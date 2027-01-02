# Publishing to your own accounts (free, official APIs)

```bash
python -m rulezero accounts                                   # which accounts are set up
python -m rulezero publish RZ042 --to facebook --at "2026-12-22 22:00"   # DRY RUN (shows the plan)
python -m rulezero publish RZ042 --to facebook,youtube --at "2026-12-22 22:00" --yes   # really posts
```

* Nothing is posted without `--yes`. `--at` is Paris time unless you give an offset.
* Scheduling: Facebook and YouTube schedule natively. Instagram and TikTok APIs can't
  schedule, so run the command at post time (omit `--at`).
* Results are appended to `output/publish_log.jsonl` (git-ignored).
* Captions/hashtags come from the episode script (`publishing_metadata`). AI/synthetic
  labels are set where the API supports it (YouTube `containsSyntheticMedia`, TikTok `is_aigc`).

## Accounts — `data/accounts.json`
One entry per account; add as many as you like. It holds only ids and the *name* of the
env var that holds the token. Put tokens in `.env` (git-ignored), never in Git.

| platform | fields | token env |
|---|---|---|
| facebook | `page_id` | long-lived **Page** access token (`pages_manage_posts`) |
| instagram | `ig_user_id` (IG Business account linked to the Page) | same Page token with `instagram_content_publish` |
| youtube | `privacy` | OAuth **refresh token** + `client_id_env` + `client_secret_env` (scope `youtube.upload`) |
| tiktok | `privacy` (`SELF_ONLY` until TikTok audits your app) | user access token (`video.publish`) |

## One-time setup
1. **Meta (Facebook + Instagram):** developers.facebook.com → create app (Business) →
   add *Facebook Login for Business* → Graph API Explorer: get a user token with
   `pages_show_list, pages_manage_posts, pages_read_engagement, instagram_basic,
   instagram_content_publish` → exchange for a long-lived token → `GET /me/accounts` gives the
   Page token; `GET /{page_id}?fields=instagram_business_account` gives `ig_user_id`.
2. **YouTube:** console.cloud.google.com → new project → enable *YouTube Data API v3* →
   OAuth client (Desktop) → get a refresh token for scope
   `https://www.googleapis.com/auth/youtube.upload` (e.g. OAuth Playground with your client).
   Default quota ≈ 6 uploads/day. Unverified apps may upload as private until Google audits them.
3. **TikTok:** developers.tiktok.com → app with *Content Posting API* (`video.publish`).
   Until TikTok approves the app, posts are private-only.
