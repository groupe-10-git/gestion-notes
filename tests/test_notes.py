import pytest

from gestion_notes.notes import admis, mention, moyenne


def test_moyenne_simple():
    assert moyenne([10, 12, 14]) == 12


def test_mentions():
    assert mention(8) == "Ajourné"
    assert mention(11) == "Passable"
    assert mention(13) == "Assez bien"
    assert mention(15) == "Bien"
    assert mention(17.5) == "Très bien"


def test_admis():
    assert admis(10)
    assert not admis(9.99)


def test_moyenne_ponderee():
    assert moyenne([10, 16], [1, 2]) == 14.0


def test_coefficients_egaux():
    assert moyenne([10, 16], [2, 2]) == moyenne([10, 16])


def test_coefficients_longueurs_differentes():
    with pytest.raises(ValueError):
        moyenne([10, 16], [1])


def test_somme_coefficients_invalide():
    with pytest.raises(ValueError):
        moyenne([10, 16], [1, -1])

    with pytest.raises(ValueError):
        moyenne([10, 16], [1, -2])
def test_mention_excellent():
    assert mention(18) == "Excellent"
    assert mention(20) == "Excellent"
    assert mention(17.5) == "Très bien"

def test_moyenne_liste_vide():
    with pytest.raises(ValueError):
        moyenne([])
