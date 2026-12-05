import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
for d in ('lesson_12_2', 'lesson_12_3', 'lesson_12_4'):
    sys.path.insert(0, str(ROOT / d))
import salary, match, kit


def test_every_pay_source_is_cited_and_ordered():
    for s in salary.SOURCES:
        assert s['url'].startswith('https://') and s['date'].startswith('2026')
        pts = [s[p] for p in salary.PCTS if p in s]
        assert pts == sorted(pts)


def test_where_positions():
    lv = next(s for s in salary.SOURCES if s['key'] == 'levels_title')
    assert salary.where(100000, lv).startswith('below p25')
    assert salary.where(155000, lv).startswith('between p50')
    assert salary.where(300000, lv).startswith('at or above p90')


def test_offer_total(capsys):
    assert salary.offer(150000, 20000, 10000) == 180000


def test_match_whole_words_only():
    assert match.found('We use RAG daily', ['rag'])
    assert not match.found('drag and drop', ['rag'])
    assert not match.found('fragile', ['rag'])


def test_sample_resumes():
    post = (ROOT / 'lesson_12_3/sample_posting.md').read_text()
    v1 = match.match(post, (ROOT / 'lesson_12_3/sample_resume.md').read_text())
    v2 = match.match(post, (ROOT / 'lesson_12_3/sample_resume_v2.md').read_text())
    assert sum(r[2] for r in v2) > sum(r[2] for r in v1)
    assert [r[1] for r in v1] == sorted((r[1] for r in v1), reverse=True)


def test_bullets_skip_skills():
    txt = 'Projects\n- did a thing\n- cut cost 40%\n\nSkills\n- Python, SQL\n'
    assert match.bullets_without_numbers(txt) == ['did a thing']


def test_kit_uses_measured_numbers():
    r = json.loads((ROOT / 'lesson_12_4/results.json').read_text())
    text = '\n'.join(kit.why_rag())
    assert f"RAG {r['m8_closed_book']['rag']}" in text
    assert all(len(l) <= 86 for q in kit.KIT.values() for l in q())
