import pytest

from gestion_notes.stats import ecart, mediane, resume_promotion


def test_ecart():
    assert ecart([8, 12, 17]) == 9


def test_mediane():
    assert mediane([12, 8, 17]) == 12
    assert mediane([8, 10, 12, 14]) == 11


def test_resume_promotion():
    resume = resume_promotion([8, 12, 16])
    assert resume["moyenne"] == 12
    assert resume["mediane"] == 12
    assert resume["ecart"] == 8
    assert resume["reussite"] == 66.7


def test_resume_promotion_liste_vide():
    with pytest.raises(ValueError):
        resume_promotion([])
