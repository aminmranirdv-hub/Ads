"""SQLite content database: concepts, scripts, characters, episodes, assets, metadata, performance."""
from __future__ import annotations

import json
import sqlite3
from pathlib import Path

from . import config

SCHEMA = """
CREATE TABLE IF NOT EXISTS concepts (
  id TEXT PRIMARY KEY, title TEXT, rule TEXT, category TEXT, hook_type TEXT,
  logline TEXT, twist TEXT, question TEXT, tags TEXT, scores TEXT, score_total INTEGER,
  experimental INTEGER DEFAULT 0, status TEXT DEFAULT 'idea', source TEXT DEFAULT 'editorial',
  created_at TEXT DEFAULT CURRENT_TIMESTAMP);
CREATE TABLE IF NOT EXISTS characters (
  id TEXT PRIMARY KEY, name TEXT, data TEXT);
CREATE TABLE IF NOT EXISTS scripts (
  concept_id TEXT PRIMARY KEY REFERENCES concepts(id), data TEXT, version INTEGER DEFAULT 1,
  updated_at TEXT DEFAULT CURRENT_TIMESTAMP);
CREATE TABLE IF NOT EXISTS episodes (
  id TEXT PRIMARY KEY, concept_id TEXT, day INTEGER, slot INTEGER, publish_at TEXT,
  status TEXT DEFAULT 'planned', video_path TEXT, metadata TEXT);
CREATE TABLE IF NOT EXISTS assets (
  id INTEGER PRIMARY KEY AUTOINCREMENT, concept_id TEXT, kind TEXT, path TEXT,
  provider TEXT, note TEXT, created_at TEXT DEFAULT CURRENT_TIMESTAMP);
CREATE TABLE IF NOT EXISTS performance (
  id INTEGER PRIMARY KEY AUTOINCREMENT, video_id TEXT, concept_id TEXT, platform TEXT DEFAULT 'tiktok',
  episode_title TEXT, category TEXT, hook_type TEXT, duration REAL, published_at TEXT,
  views INTEGER, likes INTEGER, comments INTEGER, shares INTEGER, avg_watch_time REAL,
  completion_rate REAL, profile_visits INTEGER, new_followers INTEGER,
  is_mock INTEGER DEFAULT 0, recorded_at TEXT DEFAULT CURRENT_TIMESTAMP);
"""


def connect(path: Path | None = None) -> sqlite3.Connection:
    path = Path(path or config.DB_PATH)
    path.parent.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(path)
    con.row_factory = sqlite3.Row
    con.executescript(SCHEMA)
    return con


def upsert_concept(con, c: dict, source: str = "editorial") -> None:
    from .scoring import score_concept
    s = score_concept(c)
    con.execute(
        """INSERT INTO concepts (id,title,rule,category,hook_type,logline,twist,question,tags,scores,score_total,experimental,source)
           VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)
           ON CONFLICT(id) DO UPDATE SET title=excluded.title, rule=excluded.rule, category=excluded.category,
             hook_type=excluded.hook_type, logline=excluded.logline, twist=excluded.twist, question=excluded.question,
             tags=excluded.tags, scores=excluded.scores, score_total=excluded.score_total, experimental=excluded.experimental""",
        (c["id"], c["title"], c["rule"], c["category"], c.get("hook_type", ""), c.get("logline", ""),
         c.get("twist", ""), c.get("question", ""), json.dumps(c.get("tags", [])), json.dumps(s),
         s["total"], int(c.get("experimental", False)), source))


def concepts(con) -> list[dict]:
    out = []
    for r in con.execute("SELECT * FROM concepts ORDER BY id"):
        d = dict(r)
        d["tags"] = json.loads(d["tags"] or "[]")
        d["scores"] = json.loads(d["scores"] or "{}")
        out.append(d)
    return out


def save_script(con, script: dict) -> None:
    con.execute("""INSERT INTO scripts (concept_id,data) VALUES (?,?)
                   ON CONFLICT(concept_id) DO UPDATE SET data=excluded.data, version=version+1,
                   updated_at=CURRENT_TIMESTAMP""", (script["concept_id"], json.dumps(script)))


def get_script(con, concept_id: str) -> dict | None:
    r = con.execute("SELECT data FROM scripts WHERE concept_id=?", (concept_id,)).fetchone()
    return json.loads(r["data"]) if r else None


def add_asset(con, concept_id, kind, path, provider, note=""):
    con.execute("INSERT INTO assets (concept_id,kind,path,provider,note) VALUES (?,?,?,?,?)",
                (concept_id, kind, str(path), provider, note))
