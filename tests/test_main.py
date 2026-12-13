import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from main import CANDIDATES, score, winner


def test_pool_has_twelve_candidates():
    assert len(CANDIDATES) == 12


def test_every_candidate_is_one_line():
    for line in CANDIDATES:
        assert "\n" not in line
        assert line.endswith(".")


def test_winner_is_in_pool():
    assert winner() in CANDIDATES


def test_winner_scores_highest():
    best = winner()
    for line in CANDIDATES:
        assert score(best) >= score(line)


def test_winner_is_an_excuse():
    text = winner().lower()
    assert "sorry" in text or "late" in text or "alarm" in text


def test_winner_length_is_sprint_sized():
    assert 60 <= len(winner()) <= 145
