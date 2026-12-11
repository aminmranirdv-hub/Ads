import json
import os
import subprocess
import tempfile
from pathlib import Path

import pytest

TMP = tempfile.mkdtemp()
os.environ["RZ_DB_PATH"] = str(Path(TMP) / "t.db")
os.environ["RZ_OUTPUT_DIR"] = TMP
os.environ.setdefault("RZ_LLM_PROVIDER", "none")
os.environ.setdefault("RZ_TTS_PROVIDER", "none")
os.environ.setdefault("RZ_IMAGE_PROVIDER", "procedural")

from rulezero import analytics, calendar, config, db, generator, production, recommend  # noqa: E402
from rulezero.cli import load_seed, mock_data  # noqa: E402
from rulezero.scoring import CRITERIA, score_concept  # noqa: E402

CONCEPTS = json.loads((config.DATA_DIR / "concepts.json").read_text())
SCRIPTS = [json.loads(p.read_text()) for p in sorted((config.DATA_DIR / "scripts").glob("*.json"))]


@pytest.fixture()
def con():
    c = db.connect(Path(tempfile.mkdtemp()) / "x.db")
    load_seed(c)
    return c


def test_forty_unique_concepts_with_mix():
    assert len(CONCEPTS) >= 40
    assert len({c["rule"] for c in CONCEPTS}) == len(CONCEPTS)
    mix = {k: sum(c["category"] == k for c in CONCEPTS[:40]) for k in "ABCD"}
    assert mix == {"A": 20, "B": 10, "C": 6, "D": 4}


def test_scoring_bounds_and_threshold():
    assert sum(CRITERIA.values()) == 100
    for c in CONCEPTS:
        s = score_concept(c)
        assert 0 <= s["total"] <= 100 and s["rationale"]
        assert s["passes"]  # all editorial concepts pass or are flagged experimental
    weak = score_concept({"rule": "a " * 30, "category": "A"})
    assert weak["method"] == "heuristic" and weak["total"] < 70 and not weak["passes"]


def test_ten_scripts_follow_structure():
    assert len(SCRIPTS) >= 10
    chars = production.load_characters()
    for s in SCRIPTS:
        sc = s["scenes"]
        assert sc[0]["phase"] == "hook" and sc[0]["end"] <= (8 if s.get("length_experiment") else 3)
        assert any(x["phase"] == "twist" for x in sc)
        assert 20 <= s["duration"] <= (65 if s.get("length_experiment") else 40)
        assert all(a["end"] == b["start"] for a, b in zip(sc, sc[1:]))
        for x in sc:
            for cid in x["visual"]["characters"]:
                assert cid in chars, cid
        words = sum(len(x["narration"].split()) for x in sc)
        assert words / s["duration"] <= (3.6 if s.get("length_experiment") else 3.2), (s["concept_id"], words)  # speakable pace


def test_visual_prompts_lock_characters():
    s = next(s for s in SCRIPTS if s["concept_id"] == "RZ014")
    p = production.all_visual_prompts(s)
    assert len(p) == len(s["scenes"])
    assert "thick round glasses" in p[1]["image_prompt"] and "9:16" in p[0]["image_prompt"]


def test_subtitles_and_metadata():
    s = SCRIPTS[0]
    srt = production.subtitles_srt(s)
    assert "-->" in srt and "00:00:00,000" in srt
    assert "Style: Caption" in production.subtitles_ass(s)
    m = production.publishing_metadata(s, episode_no=1)
    assert m["tiktok"]["ai_generated_content_label"] and "Fictional" in m["caption"]
    assert len(m["tiktok"]["caption"]) <= 2200


def test_calendar_has_40_unique_slots():
    cal = calendar.build()
    assert len(cal) == 40 and len({c["concept_id"] for c in cal}) == 40
    assert {c["day"] for c in cal} == set(range(1, 11))
    assert all(c["scripted"] for c in cal if c["day"] <= 2)


def test_metrics_formulas():
    m = analytics.metrics({"views": 10000, "likes": 800, "comments": 100, "shares": 100, "new_followers": 50,
                           "avg_watch_time": 15, "duration": 30})
    assert m["follower_conversion_pct"] == 0.5 and m["followers_per_1k"] == 5.0
    assert m["share_rate_pct"] == 1.0 and m["engagement_rate_pct"] == 10.0 and m["watch_ratio"] == 0.5
    assert analytics.metrics({"views": 0})["followers_per_1k"] is None


def test_mock_data_excluded_by_default(con):
    mock_data(con, 10)
    assert analytics.rows(con) == []
    assert "note" in analytics.daily_report(con)
    rep = analytics.daily_report(con, include_mock=True)
    assert rep["videos_analyzed"] == 10 and rep["includes_mock_data"]


def test_recommend_diverse(con):
    mock_data(con, 8)
    recs = recommend.recommend(con, 4, include_mock=True)
    assert len(recs) == 4 and len({r["category"] for r in recs}) >= 2
    assert all(r["why"] for r in recs)


def test_offline_generation_is_labelled():
    items, source = generator.generate_concepts(3, CONCEPTS, seed=1)
    assert source == "offline-draft" and all("offline-draft" in i["tags"] for i in items)
    s, src = generator.generate_script(CONCEPTS[1])
    assert src == "offline-skeleton" and s["status"] == "draft"


@pytest.mark.slow
def test_render_video(tmp_path):
    from rulezero import assembly
    s = json.loads(json.dumps(SCRIPTS[0]))
    s["scenes"] = s["scenes"][:2]
    log = assembly.assemble(s, tmp_path, episode_no=1)
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                          "-of", "csv=p=0", log["video"]], capture_output=True, text=True).stdout.strip()
    assert out == "1080,1920"
    assert (log["narration"] or "").endswith("RZ001.mp3") or log["narration"] is None
