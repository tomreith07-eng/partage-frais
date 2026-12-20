"""Montants en centimes et partage équitable d'une dépense."""

import re


def centimes(texte):
    """Accepte 12, 12.5 ou 12,50 sans passer par un nombre flottant."""
    montant = texte.strip().replace(",", ".")
    if not re.fullmatch(r"[0-9]{1,7}(?:\.[0-9]{1,2})?", montant):
        raise ValueError(f"Montant invalide « {texte} » (exemple valide : 12,50).")
    euros, _, fraction = montant.partition(".")
    return 100 * int(euros) + int(fraction.ljust(2, "0"))


def afficher(montant):
    euros, reste = divmod(abs(montant), 100)
    signe = "-" if montant < 0 else ""
    return f"{signe}{euros},{reste:02d} €"


def repartir(total, nombre):
    """Les premiers participants prennent chacun un centime du reste."""
    if type(total) is not int or total < 0:
        raise ValueError("Le total doit être un nombre entier positif ou nul.")
    if type(nombre) is not int or nombre < 1:
        raise ValueError("Il faut au moins une personne.")
    base, reste = divmod(total, nombre)
    return [base + 1 if i < reste else base for i in range(nombre)]
