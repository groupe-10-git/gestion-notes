# Changelog

Généré par `outils/prochaine_version.py` à partir des messages de commit.

## Non publié (version proposée : 1.1.0)

### Nouveautés

- feat(outils): version SemVer proposée et CHANGELOG générés depuis les commits

### Intégration continue

- ci(ia): pré-revue des pull requests par Gemini

## v1.0.1

### Corrections

- fix(lecture): accepte les CSV enregistrés en UTF-8 avec BOM (#53)

### Tests

- test(lecture): reproduit le plantage sur un CSV enregistré avec BOM

## v1.0.0

### Nouveautés

- feat(cli): option --tri pour classer par nom ou par moyenne
- feat(cli): afficher les statistiques de la promotion
- feat(stats): résumé de la promotion
- feat(notes): ajoute la mention Excellent à partir de 18
- feat(cli): add JSON export option
- feat(export): add JSON export support
- feat(notes): ajouter la moyenne pondérée et valider les coefficients
- feat(cli): afficher Admis ou Ajourné
- feat: squelette du site du projet
- feat: option --export dans la ligne de commande
- feat: interface en ligne de commande
- feat: export CSV du classement
- feat: statistiques (écart et médiane)
- feat: classement des étudiants
- feat: lecture d'un fichier CSV de notes
- feat: mentions et admission
- feat: calcul de la moyenne

### Corrections

- fix(ci): utilise le hook de la PR quand la branche de base n'en a pas encore
- fix(cli): avertit au lieu de s'arrêter pour un étudiant sans note
- fix(hooks): sépare la lecture des fichiers indexés du test de liste vide
- fix(hooks): pre-commit gère les noms de fichiers accentués
- fix(export): moyenne en nombre dans le JSON
- fix(notes): évite le plantage de la moyenne sur une liste vide
- fix(classement): ordre alphabétique des ex aequo
- fix(notes): enforce strict zip validation
- fix(hooks): réécrit .gitattributes en UTF-8 avec fins de ligne LF

### Documentation

- docs(readme): met à jour l'exemple de sortie et documente --tri et les statistiques
- docs(contributing): explique la fermeture automatique des issues
- docs(readme): documenter les options CLI
- docs(readme): actualiser l’exemple de sortie
- docs(readme): compléter la documentation du projet
- docs(readme): option d'export JSON
- docs(readme): lien vers le site du projet
- docs(readme): installation sous Windows, Linux et macOS
- docs(contributing): expliquer pourquoi merge plutôt que rebase après l'ouverture d'une PR
- docs(contributing): règles de branches, de commits et de revue
- docs(equipe): compléter la fiche avec les 7 membres et leurs rôles
- docs: fiche équipe à compléter
- docs: installation et utilisation dans le README

### Tests

- test(cli): vérifier l'export CSV quand le tri par nom est actif
- test(cli): vérifier le tri par nom, par défaut et les options invalides
- test(cli): valeur limite 10 pour Admis ou Ajourné
- test(export): plusieurs élèves, accents et liste vide
- test(notes): vérifie la mention Excellent
- test(notes): vérifie la moyenne d'une liste vide
- test(classement): ex aequo classés par ordre alphabétique
- test(cli): décision Admis ou Ajourné
- test: export CSV dans un dossier temporaire

### Intégration continue

- ci: relancer les checks
- ci: lance les tests, le lint et la vérification des messages sur chaque PR
- ci(issues): ferme une issue quand toutes ses cases sont cochées
- ci(release): publication automatique d'une release à chaque tag v*
- ci(site): déploiement de GitHub Pages depuis main et les tags
- ci(dependabot): mises à jour hebdomadaires de pip et des actions

### Refactorisation

- refactor: tri plus lisible du classement
- refactor: moyenne arrondie à deux décimales
