"""Statistiques simples sur une liste de notes."""


def ecart(notes):
    """Écart entre la meilleure et la moins bonne note."""
    return max(notes) - min(notes)


def mediane(notes):
    """Valeur du milieu de la liste triée (moyenne des deux du milieu si la taille est paire)."""
    triees = sorted(notes)
    milieu = len(triees) // 2
    if len(triees) % 2:
        return triees[milieu]
    return (triees[milieu - 1] + triees[milieu]) / 2


def resume_promotion(moyennes):
    """Moyenne, médiane, écart et taux de réussite (en %) d'une liste de moyennes."""
    if not moyennes:
        raise ValueError("aucune moyenne")
    admis = sum(1 for m in moyennes if m >= 10)
    return {
        "moyenne": round(sum(moyennes) / len(moyennes), 2),
        "mediane": mediane(moyennes),
        "ecart": round(ecart(moyennes), 2),
        "reussite": round(100 * admis / len(moyennes), 1),
    }
