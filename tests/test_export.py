import json

from gestion_notes.export import exporter_csv, exporter_json


def test_export(tmp_path):
    fichier = tmp_path / "classement.csv"
    exporter_csv([(1, "Carine", 17.0), (2, "Abena", 13.0)], fichier)
    lignes = fichier.read_text(encoding="utf-8").splitlines()
    assert lignes[0] == "rang;nom;moyenne;mention"
    assert lignes[1] == "1;Carine;17.00;Très bien"

def test_export_json(tmp_path):
    fichier = tmp_path / "classement.json"

    exporter_json([(1, "Carine", 17.0)], fichier)

    import json
    donnees = json.loads(fichier.read_text(encoding="utf-8"))

    assert donnees[0]["rang"] == 1
    assert donnees[0]["nom"] == "Carine"
    assert donnees[0]["moyenne"] == 17.0
    assert donnees[0]["mention"] == "Très bien"

def test_export_json_plusieurs_eleves_et_accents(tmp_path):
    fichier = tmp_path / "classement.json"
    exporter_json([(1, "Zoé", 18.5), (2, "Abena", 13.0)], fichier)
    texte = fichier.read_text(encoding="utf-8")
    assert "Zoé" in texte
    assert "\\u00e9" not in texte
    donnees = json.loads(texte)
    assert [eleve["nom"] for eleve in donnees] == ["Zoé", "Abena"]
    assert donnees[0]["moyenne"] == 18.5

def test_export_json_liste_vide(tmp_path):
    fichier = tmp_path / "classement.json"
    exporter_json([], fichier)
    assert json.loads(fichier.read_text(encoding="utf-8")) == []

