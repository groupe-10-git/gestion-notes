# Contribuer à gestion-notes

Ces règles ont été adoptées par toute l'équipe. Elles s'appliquent à chaque contribution.

## 1. Avant de commencer

Chaque membre commite avec **son propre compte** :

```bash
git config --global user.name "NOM Prénom"
git config --global user.email "<adresse liée à votre compte GitHub>"
```

Activez les hooks partagés (dossier `.githooks/`, voir l'issue #11) :

```bash
git config core.hooksPath .githooks
```

## 2. Branches (GitFlow)

| Branche | Rôle | Créée depuis | Fusionnée dans |
|---|---|---|---|
| `main` | versions publiées uniquement | - | - |
| `develop` | intégration du travail en cours | `main` | - |
| `feature/<n°>-<sujet>` | une issue (fonctionnalité, docs, CI…) | `develop` | `develop` |
| `fix/<n°>-<sujet>` | un bug trouvé avant publication | `develop` | `develop` |
| `release/<x.y.z>` | préparation d'une version | `develop` | `main`, puis `develop` |
| `hotfix/<x.y.z>` | bug en production | `main` | `main`, puis `develop` |

- Personne ne pousse directement sur `main` ni sur `develop` : tout passe par une pull request.
- Personne ne modifie de fichier depuis l'éditeur web de GitHub.
- Pas de `git push --force` sur une branche partagée.
- Aucun secret (`.env`, clé, mot de passe) ni fichier généré dans le dépôt.

## 3. Messages de commit (Conventional Commits)

```
type(portée): description courte au présent, en français

Corps facultatif : pourquoi ce changement.

Closes #12
```

Types : `feat`, `fix`, `docs`, `style`, `refactor`, `test`, `perf`, `build`, `ci`, `chore`, `revert`.
Un `!` après le type (`feat!:`) signale un changement incompatible.

Portées courantes : `notes`, `classement`, `stats`, `lecture`, `export`, `cli`, `equipe`, `hooks`, `ci`, `site`, `deps`, `release`.

Un commit = une modification logique. Pas de commit « wip », « test » ou « correction typo » dans une pull request.

## 4. Cycle d'une contribution

```bash
git switch develop && git pull
git switch -c feature/3-moyenne-ponderee
# ... commits ...
git fetch
git rebase -i origin/develop     # se mettre à jour et nettoyer avant la revue
git push -u origin feature/3-moyenne-ponderee
gh pr create --base develop --fill
```

- La pull request vise `develop` et contient `Closes #<n°>`.
- Si du code a été écrit avec un outil d'IA, l'auteur le signale dans la description.
- **Conflit avec `develop` une fois la PR ouverte** : on le résout en local avec `git merge origin/develop`, on lance les tests, puis `git push` (sans force).
  - **Pourquoi un merge et pas un rebase à ce stade** : une fois la PR ouverte, la branche est partagée avec le relecteur. Un rebase réécrirait les commits déjà poussés (nouvelles empreintes) et obligerait à un `git push --force` : les commentaires de revue ne correspondraient plus au code, et on pourrait écraser ce qu'un relecteur a récupéré avec `gh pr checkout`.
  - Le `git rebase -i` reste réservé au nettoyage **avant** l'ouverture de la PR, quand personne d'autre n'utilise la branche.

### Fermeture des issues

- Une issue de code se ferme toute seule quand sa pull request, qui contient `Closes #<n°>`, est fusionnée dans `develop`.
- Une issue dont toutes les cases sont cochées est fermée automatiquement (workflow `fermeture-issues.yml`, voir l'issue #42). C'est utile pour les issues sans pull request, comme le wiki ou les réglages du dépôt.
- Sur une issue de code, on ne coche les cases qu'**après** la fusion de la pull request, sinon l'issue se fermerait trop tôt.

## 5. Revue de code

- Au moins **une approbation** d'un autre membre ; l'auteur ne s'approuve jamais.
- Le relecteur lit l'onglet *Files changed*, peut tester en local (`gh pr checkout <n°>`) et laisse **au moins un vrai commentaire**.
- On commente le code, pas la personne ; une question vaut mieux qu'un ordre.
- Toutes les conversations sont résolues avant la fusion.
- L'auteur fusionne avec **« Create a merge commit »**, puis la branche est supprimée.

## 6. Versions

Numérotation [SemVer](https://semver.org/lang/fr/) : `fix` donne un correctif (1.0.1), `feat` une version mineure (1.1.0), `!` une version majeure (2.0.0).
Chaque version est marquée par un tag annoté `vX.Y.Z` posé sur `main`.
