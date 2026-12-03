"""Calcul des moyennes et des mentions."""


def moyenne(notes, coefficients=None):
    """Calcule la moyenne simple ou pondérée."""
    if not notes:
        raise ValueError("Impossible de calculer une moyenne : aucune note.")

    if coefficients is None:
        return round(sum(notes) / len(notes), 2)

    if len(notes) != len(coefficients):
        raise ValueError("Le nombre de notes et de coefficients doit être identique.")

    if any(c <= 0 for c in coefficients):
        raise ValueError("Les coefficients doivent être positifs.")

    total = sum(n * c for n, c in zip(notes, coefficients, strict=True))
    total_coefficients = sum(coefficients)

    if total_coefficients <= 0:
        raise ValueError("La somme des coefficients doit être positive.")

    return round(total / total_coefficients, 2)

def mention(m):
    """Mention correspondant à une moyenne sur 20."""
    if m < 10:
        return "Ajourné"
    if m < 12:
        return "Passable"
    if m < 14:
        return "Assez bien"
    if m < 16:
        return "Bien"
    if m < 18:
        return "Très bien"
    return "Excellent"


def admis(m):
    """Un étudiant est admis à partir de 10 de moyenne."""
    return m >= 10
