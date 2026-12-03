"""Version SemVer proposée et CHANGELOG, à partir des messages Conventional Commits.

Usage :
    python outils/prochaine_version.py              # affiche la prochaine version proposée
    python outils/prochaine_version.py --changelog  # écrit aussi CHANGELOG.md

Règles SemVer appliquées aux commits depuis le dernier tag v* :
    type! ou « BREAKING CHANGE » -> version majeure (2.0.0)
    feat                         -> version mineure (1.1.0)
    fix ou perf                  -> correctif (1.0.2)
    autres types                 -> pas de nouvelle version nécessaire
"""
import re
import subprocess
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
MOTIF = re.compile(r"^(?P<type>[a-z]+)(\([^)]*\))?(?P<rupture>!)?: (?P<sujet>.+)")
SECTIONS = {
    "feat": "Nouveautés",
    "fix": "Corrections",
    "perf": "Performances",
    "docs": "Documentation",
    "test": "Tests",
    "ci": "Intégration continue",
    "refactor": "Refactorisation",
}


def git(*args):
    return subprocess.run(
        ["git", *args], cwd=RACINE, capture_output=True, text=True, encoding="utf-8", check=True
    ).stdout


def tags():
    """Tags v*, du plus ancien au plus récent."""
    return git("tag", "--list", "v*", "--sort=v:refname").split()


def commits(debut, fin="HEAD"):
    """Commits (hors fusions) entre deux références : liste de (type, rupture, sujet)."""
    plage = f"{debut}..{fin}" if debut else fin
    resultat = []
    for bloc in git("log", plage, "--no-merges", "--format=%s%x1f%b%x1e").split("\x1e"):
        if not bloc.strip():
            continue
        sujet, _, corps = bloc.strip().partition("\x1f")
        m = MOTIF.match(sujet)
        if m:
            rupture = bool(m["rupture"]) or "BREAKING CHANGE" in corps
            resultat.append((m["type"], rupture, sujet))
    return resultat


def prochaine_version(actuelle, liste):
    """Applique les règles SemVer ; renvoie None si aucun commit ne justifie une version."""
    majeure, mineure, correctif = (int(x) for x in actuelle.lstrip("v").split("."))
    if any(rupture for _, rupture, _ in liste):
        return f"{majeure + 1}.0.0"
    if any(t == "feat" for t, _, _ in liste):
        return f"{majeure}.{mineure + 1}.0"
    if any(t in ("fix", "perf") for t, _, _ in liste):
        return f"{majeure}.{mineure}.{correctif + 1}"
    return None


def section(titre, liste):
    lignes = [f"## {titre}", ""]
    for type_, nom in SECTIONS.items():
        sujets = [s for t, _, s in liste if t == type_]
        if sujets:
            lignes += [f"### {nom}", ""] + [f"- {s}" for s in sujets] + [""]
    if len(lignes) == 2:
        lignes += ["Aucun changement notable.", ""]
    return lignes


def changelog():
    liste_tags = tags()
    lignes = [
        "# Changelog",
        "",
        "Généré par `outils/prochaine_version.py` à partir des messages de commit.",
        "",
    ]
    en_cours = commits(liste_tags[-1] if liste_tags else None)
    proposee = prochaine_version(liste_tags[-1], en_cours) if liste_tags else None
    titre = f"Non publié (version proposée : {proposee})" if proposee else "Non publié"
    lignes += section(titre, en_cours)
    for i in range(len(liste_tags) - 1, -1, -1):
        precedent = liste_tags[i - 1] if i > 0 else None
        lignes += section(liste_tags[i], commits(precedent, liste_tags[i]))
    return "\n".join(lignes).rstrip() + "\n"


def main():
    liste_tags = tags()
    if not liste_tags:
        print("Aucun tag v* : première version à publier, 1.0.0 conseillé.")
        return
    dernier = liste_tags[-1]
    proposee = prochaine_version(dernier, commits(dernier))
    if proposee:
        print(f"Dernière version : {dernier} -> version proposée : {proposee}")
    else:
        print(f"Dernière version : {dernier} -> aucun feat/fix depuis, pas de nouvelle version")
    if "--changelog" in sys.argv:
        (RACINE / "CHANGELOG.md").write_text(changelog(), encoding="utf-8")
        print("CHANGELOG.md mis à jour")


if __name__ == "__main__":
    main()
