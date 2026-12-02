from gestion_notes.__main__ import main


def _lignes_classement(capsys, contenu_csv, tmp_path):
    fichier = tmp_path / "notes.csv"
    fichier.write_text(contenu_csv, encoding="utf-8")
    main([str(fichier)])
    sortie = capsys.readouterr().out
    return [ligne for ligne in sortie.splitlines() if ligne.strip()]


def test_admis_en_fin_de_ligne(capsys, tmp_path):
    lignes = _lignes_classement(capsys, "Alice;16;18\n", tmp_path)
    assert lignes[0].endswith("Admis")


def test_ajourne_en_fin_de_ligne(capsys, tmp_path):
    lignes = _lignes_classement(capsys, "Bob;8;10\n", tmp_path)
    assert lignes[0].endswith("Ajourné")


def test_valeur_limite_10_admis(capsys, tmp_path):
    lignes = _lignes_classement(capsys, "Eve;10;10\n", tmp_path)
    assert lignes[0].endswith("Admis")


def test_moyenne_9_5_ajournee(capsys, tmp_path):
    lignes = _lignes_classement(capsys, "Bob;9;10\n", tmp_path)
    assert lignes[0].endswith("Ajourné")
