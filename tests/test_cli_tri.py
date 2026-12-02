import sys

import pytest

from gestion_notes.__main__ import main


def test_tri_par_nom(tmp_path, capsys):
    # 1. Créer un faux fichier CSV
    fichier = tmp_path / "notes.csv"
    fichier.write_text("Bella;13\nAbena;13\nCarine;17\n", encoding="utf-8")

    # 2. Simuler la commande : python -m gestion_notes <fichier> --tri nom
    sys.argv = ["gestion_notes", str(fichier), "--tri", "nom"]
    main()

    # 3. Récupérer l'affichage
    sortie = capsys.readouterr().out
    lignes = [ligne for ligne in sortie.splitlines() if ligne.strip()]

    # 4. Extraire les noms (on ignore le rang et les autres colonnes)
    # Le format actuel est : "  1  Carine        17.00  Très bien"
    noms = []
    for ligne in lignes:
        mots = ligne.split()
        if len(mots) >= 2 and mots[0].isdigit():
            noms.append(mots[1])

    # 5. Vérifier que c'est bien trié par ordre alphabétique
    assert noms == ["Abena", "Bella", "Carine"]


def test_tri_moyenne_defaut(tmp_path, capsys):
    # 1. Même fichier CSV
    fichier = tmp_path / "notes.csv"
    fichier.write_text("Bella;13\nAbena;13\nCarine;17\n", encoding="utf-8")

    # 2. Simuler la commande sans l'option (ou avec --tri moyenne)
    sys.argv = ["gestion_notes", str(fichier)]
    main()

    # 3. Récupérer l'affichage
    sortie = capsys.readouterr().out
    lignes = [ligne for ligne in sortie.splitlines() if ligne.strip()]

    noms = []
    for ligne in lignes:
        mots = ligne.split()
        if len(mots) >= 2 and mots[0].isdigit():
            noms.append(mots[1])

    # 4. Carine est première (17), puis Abena et Bella (ex aequo, ordre alphabétique)
    assert noms == ["Carine", "Abena", "Bella"]


def test_tri_invalide(tmp_path):
    # 1. Même fichier CSV
    fichier = tmp_path / "notes.csv"
    fichier.write_text("Bella;13\n", encoding="utf-8")

    # 2. Simuler une option invalide
    sys.argv = ["gestion_notes", str(fichier), "--tri", "bidon"]

    # 3. Vérifier qu'argparse refuse l'option (SystemExit)
    with pytest.raises(SystemExit):
        main()
def test_export_csv_trie_par_nom(tmp_path):
    # 1. Fichier de notes
    fichier = tmp_path / "notes.csv"
    fichier.write_text("Bella;13\nAbena;13\nCarine;17\n", encoding="utf-8")
    export_csv = tmp_path / "export.csv"

    # 2. Simuler l'export avec --tri nom
    sys.argv = ["gestion_notes", str(fichier), "--tri", "nom", "--export", str(export_csv)]
    main()

    # 3. Lire le fichier CSV exporté
    contenu = export_csv.read_text(encoding="utf-8")

    # 4. Vérifier que "Abena" apparaît avant "Bella" et "Carine"
    assert contenu.index("Abena") < contenu.index("Bella") < contenu.index("Carine")
