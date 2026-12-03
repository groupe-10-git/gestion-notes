"""Ligne de commande : python -m gestion_notes donnees/exemple.csv"""
import argparse
import sys

from .classement import classer
from .export import exporter_csv, exporter_json
from .lecture import lire_csv
from .notes import admis, mention
from .stats import resume_promotion


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="gestion_notes",
        description="Classement d'une promotion",
    )
    parser.add_argument(
        "fichier",
        help="fichier CSV de notes (nom;note1;note2;...)",
    )
    parser.add_argument(
        "--export",
        metavar="FICHIER",
        help="exporter le classement en CSV",
    )
    parser.add_argument(
        "--json",
        metavar="FICHIER",
        help="exporter le classement en JSON",
    )
    parser.add_argument(
        "--tri",
        choices=["moyenne", "nom"],
        default="moyenne",
        help="ordre d'affichage (par défaut : moyenne)",
    )
    args = parser.parse_args(argv)

    etudiants = lire_csv(args.fichier)
    sans_notes = [nom for nom, notes in etudiants.items() if not notes]
    for nom in sans_notes:
        print(f"Avertissement : {nom} n'a pas de notes.", file=sys.stderr)
        del etudiants[nom]

    lignes = classer(etudiants)

    if args.tri == "nom":
        lignes = sorted(lignes, key=lambda ligne: ligne[1])

    for rang, nom, moy in lignes:
        decision = "Admis" if admis(moy) else "Ajourné"
        print(f"{rang:>3}  {nom:<12} {moy:6.2f}  {mention(moy):<11} {decision}")

    if lignes:
        stats = resume_promotion([moy for _, _, moy in lignes])
        print(
            f"Promotion : moyenne {stats['moyenne']:.2f}"
            f" · médiane {stats['mediane']:.2f}"
            f" · écart {stats['ecart']:.2f}"
            f" · réussite {stats['reussite']:.1f} %"
        )

    if args.export:
        exporter_csv(lignes, args.export)
        print(f"Classement exporté dans {args.export}")

    if args.json:
        exporter_json(lignes, args.json)
        print(f"Classement exporté dans {args.json}")


if __name__ == "__main__":
    main()
