# Changelog

Généré par `outils/prochaine_version.py` à partir des messages de commit.

## Non publié

### Intégration continue

- ci(ia): prÃ©-revue des pull requests par Gemini

## v1.0.1

### Corrections

- fix(lecture): accepte les CSV enregistrÃ©s en UTF-8 avec BOM (#53)

### Tests

- test(lecture): reproduit le plantage sur un CSV enregistrÃ© avec BOM

## v1.0.0

### Nouveautés

- feat(cli): option --tri pour classer par nom ou par moyenne
- feat(cli): afficher les statistiques de la promotion
- feat(stats): rÃ©sumÃ© de la promotion
- feat(notes): ajoute la mention Excellent Ã  partir de 18
- feat(cli): add JSON export option
- feat(export): add JSON export support
- feat(notes): ajouter la moyenne pondÃ©rÃ©e et valider les coefficients
- feat(cli): afficher Admis ou AjournÃ©
- feat: squelette du site du projet
- feat: option --export dans la ligne de commande
- feat: interface en ligne de commande
- feat: export CSV du classement
- feat: statistiques (Ã©cart et mÃ©diane)
- feat: classement des Ã©tudiants
- feat: lecture d'un fichier CSV de notes
- feat: mentions et admission
- feat: calcul de la moyenne

### Corrections

- fix(ci): utilise le hook de la PR quand la branche de base n'en a pas encore
- fix(cli): avertit au lieu de s'arrÃªter pour un Ã©tudiant sans note
- fix(hooks): sÃ©pare la lecture des fichiers indexÃ©s du test de liste vide
- fix(hooks): pre-commit gÃ¨re les noms de fichiers accentuÃ©s
- fix(export): moyenne en nombre dans le JSON
- fix(notes): Ã©vite le plantage de la moyenne sur une liste vide
- fix(classement): ordre alphabÃ©tique des ex aequo
- fix(notes): enforce strict zip validation
- fix(hooks): rÃ©Ã©crit .gitattributes en UTF-8 avec fins de ligne LF

### Documentation

- docs(readme): met Ã  jour l'exemple de sortie et documente --tri et les statistiques
- docs(contributing): explique la fermeture automatique des issues
- docs(readme): documenter les options CLI
- docs(readme): actualiser lâ€™exemple de sortie
- docs(readme): complÃ©ter la documentation du projet
- docs(readme): option d'export JSON
- docs(readme): lien vers le site du projet
- docs(readme): installation sous Windows, Linux et macOS
- docs(contributing): expliquer pourquoi merge plutÃ´t que rebase aprÃ¨s l'ouverture d'une PR
- docs(contributing): rÃ¨gles de branches, de commits et de revue
- docs(equipe): complÃ©ter la fiche avec les 7 membres et leurs rÃ´les
- docs: fiche Ã©quipe Ã  complÃ©ter
- docs: installation et utilisation dans le README

### Tests

- test(cli): vÃ©rifier l'export CSV quand le tri par nom est actif
- test(cli): vÃ©rifier le tri par nom, par dÃ©faut et les options invalides
- test(cli): valeur limite 10 pour Admis ou AjournÃ©
- test(export): plusieurs Ã©lÃ¨ves, accents et liste vide
- test(notes): vÃ©rifie la mention Excellent
- test(notes): vÃ©rifie la moyenne d'une liste vide
- test(classement): ex aequo classÃ©s par ordre alphabÃ©tique
- test(cli): dÃ©cision Admis ou AjournÃ©
- test: export CSV dans un dossier temporaire

### Intégration continue

- ci: relancer les checks
- ci: lance les tests, le lint et la vÃ©rification des messages sur chaque PR
- ci(issues): ferme une issue quand toutes ses cases sont cochÃ©es
- ci(release): publication automatique d'une release Ã  chaque tag v*
- ci(site): dÃ©ploiement de GitHub Pages depuis main et les tags
- ci(dependabot): mises Ã  jour hebdomadaires de pip et des actions

### Refactorisation

- refactor: tri plus lisible du classement
- refactor: moyenne arrondie Ã  deux dÃ©cimales
