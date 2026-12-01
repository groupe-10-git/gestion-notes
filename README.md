# gestion-notes

Petit outil en Python qui calcule les moyennes, les mentions et le classement d'une promotion à partir d'un fichier CSV.

C'est le dépôt de départ du TP final du cours « Versionning avec Git et GitHub » (Bachelor 3, KEYCE). Le code est volontairement simple : ce qui compte dans ce TP, c'est la façon dont votre équipe le fait évoluer avec Git et GitHub.

## Installation

### Prérequis

- Python 3.10 ou plus (`python --version` sous Windows, `python3 --version` sous Linux et macOS)
- Git

### Windows (Git Bash)

```bash
git clone https://github.com/groupe-10-git/gestion-notes.git
cd gestion-notes
python -m venv .venv
source .venv/Scripts/activate
pip install -e ".[dev]"
```

Sous PowerShell, l'activation se fait avec `.venv\Scripts\Activate.ps1`.

### Linux

```bash
git clone https://github.com/groupe-10-git/gestion-notes.git
cd gestion-notes
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

Sur Debian et Ubuntu, si la création de l'environnement échoue, installez d'abord le module : `sudo apt install python3-venv`.

### macOS

```bash
git clone https://github.com/groupe-10-git/gestion-notes.git
cd gestion-notes
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

### Vérifier l'installation

```bash
pytest
```

## Utilisation

```bash
python -m gestion_notes donnees/exemple.csv
python -m gestion_notes donnees/exemple.csv --export classement.csv
python -m gestion_notes donnees/exemple.csv --json classement.json
```

## Tests

```bash
pytest
ruff check .
```

## Organisation du dépôt

| Dossier | Contenu |
|---|---|
| `gestion_notes/` | le code (notes, classement, statistiques, lecture et export CSV) |
| `tests/` | les tests pytest |
| `donnees/` | un fichier de notes d'exemple |
| `site/` | le modèle de la page GitHub Pages du projet |
| `outils/` | création des labels, milestones et issues ; génération du site |

## Pour l'équipe

1. Complétez `EQUIPE.md`.
2. Créez les labels, milestones et issues : `python outils/initialiser_github.py --repo <organisation>/<depot>`.
3. Lisez l'énoncé du TP : les règles de branches, de commits et de revue y sont décrites.

## Site du projet

https://groupe-10-git.github.io/gestion-notes/
