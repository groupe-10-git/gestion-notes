# gestion-notes
Ce projet est réalisé dans le cadre du TP final
du cours « Versionning avec Git et GitHub »
(Bachelor 3, KEYCE). Il permet de mettre en
pratique le travail collaboratif avec Git et GitHub.

Petit outil Python qui calcule les moyennes, les mentions et le classement d'une promotion à partir d'un fichier CSV.

## Prérequis

- Python 3.10 ou plus récent
- Git

## Installation

### Windows (Git Bash)

```bash
git clone https://github.com/groupe-10-git/gestion-notes.git
cd gestion-notes
python -m venv .venv
source .venv/Scripts/activate
pip install -e ".[dev]"
```

Sous PowerShell, activez l'environnement avec :

```powershell
.venv\Scripts\Activate.ps1
```

### Linux

```bash
git clone https://github.com/groupe-10-git/gestion-notes.git
cd gestion-notes
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

Sur Debian ou Ubuntu, si la création de l'environnement virtuel échoue :

```bash
sudo apt install python3-venv
```

### macOS

```bash
git clone https://github.com/groupe-10-git/gestion-notes.git
cd gestion-notes
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

## Utilisation

Le fichier CSV doit contenir le nom de chaque étudiant suivi de ses notes, séparées par des points-virgules.

Afficher le classement :

```bash
python -m gestion_notes donnees/exemple.csv
```

Exemple de sortie avec le fichier fourni :

```text
  1  Carine        17.00  Très bien   Admis
  2  Emmanuel      15.00  Bien        Admis
  3  Abena         13.00  Assez bien  Admis
  4  Bella         13.00  Assez bien  Admis
  5  Fanta         11.00  Passable    Admis
  6  Daouda         9.33  Ajourné     Ajourné
Promotion : moyenne 13.05 · médiane 13.00 · écart 7.67 · réussite 83.3 %
```

### Trier par nom

Le classement utilise le tri par moyenne par défaut. Pour afficher les étudiants par ordre
alphabétique tout en conservant leur rang d'origine, utilisez `--tri nom` :

```bash
python -m gestion_notes donnees/exemple.csv --tri nom
```

```text
  3  Abena         13.00  Assez bien  Admis
  4  Bella         13.00  Assez bien  Admis
  1  Carine        17.00  Très bien   Admis
  6  Daouda         9.33  Ajourné     Ajourné
  2  Emmanuel      15.00  Bien        Admis
  5  Fanta         11.00  Passable    Admis
Promotion : moyenne 13.05 · médiane 13.00 · écart 7.67 · réussite 83.3 %
```

Le choix est donc `--tri moyenne` pour le classement par moyenne (mode par défaut) ou
`--tri nom` pour le classement alphabétique.

Si un étudiant n'a aucune note (par exemple une ligne `Gaston;`), le programme affiche
un avertissement et ne le classe pas, au lieu de s'arrêter.

Exporter le classement au format CSV :

```bash
python -m gestion_notes donnees/exemple.csv --export classement.csv
```

Exporter le classement au format JSON :

```bash
python -m gestion_notes donnees/exemple.csv --json classement.json
```

Afficher l'aide complète de la ligne de commande :

```bash
python -m gestion_notes --help
```

L'option `--export` écrit le classement dans un fichier CSV, tandis que `--json` produit
un fichier JSON. Les deux options peuvent être utilisées avec la même commande afin de
générer simultanément les deux formats.

```bash
python -m gestion_notes donnees/exemple.csv --export classement.csv --json classement.json
```

## Tests et qualité du code

Installer les dépendances de développement (déjà inclus dans l'installation) puis lancer :

```bash
pytest
ruff check .
```

## Organisation du dépôt

| Dossier | Contenu |
|---|---|
| `gestion_notes/` | Code Python : calcul des notes, classement, lecture, statistiques et export |
| `tests/` | Tests automatisés avec pytest |
| `donnees/` | Fichier CSV d'exemple |
| `outils/` | Scripts d'initialisation GitHub et de génération du site |
| `site/` | Fichiers sources du site GitHub Pages |

## Site du projet

[Consulter le site Gestion-notes](https://groupe-10-git.github.io/gestion-notes/)

## Contribution

Consultez [CONTRIBUTING.md](CONTRIBUTING.md) pour connaître les conventions de branches, de commits, les hooks partagés et la procédure de revue des Pull Requests.
