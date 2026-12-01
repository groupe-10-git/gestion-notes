"""Export du classement."""
import csv
import json

from .notes import mention


def exporter_csv(lignes, chemin):
    """Écrit le classement [(rang, nom, moyenne)] dans un fichier CSV."""
    with open(chemin, "w", encoding="utf-8", newline="") as f:
        sortie = csv.writer(f, delimiter=";")
        sortie.writerow(["rang", "nom", "moyenne", "mention"])
        for rang, nom, moy in lignes:
            sortie.writerow([rang, nom, f"{moy:.2f}", mention(moy)])
def exporter_json(lignes, chemin):
    """Écrit le classement dans un fichier JSON."""
    donnees = []

    for rang, nom, moy in lignes:
        donnees.append({
            "rang": rang,
            "nom": nom,
            "moyenne": round(moy, 2),
            "mention": mention(moy)
        })

    with open(chemin, "w", encoding="utf-8") as f:
        json.dump(donnees, f, ensure_ascii=False, indent=2)
