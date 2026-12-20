"""Depuis le dossier du projet, lancer python -m unittest discover -s tests -v."""

import itertools
from pathlib import Path
import subprocess
import sys
import unittest

SRC = Path(__file__).resolve().parents[1] / "src"
sys.path.insert(0, str(SRC))
from main import lire_avances, resultat
from partage import afficher, centimes, repartir
from soldes import bilan, remboursements


class TestPartage(unittest.TestCase):
    def test_conversion(self):
        for texte, valeur in [("0,01", 1), (" 4.5 ", 450), ("12", 1200), ("0", 0)]:
            self.assertEqual(centimes(texte), valeur)
        self.assertEqual(afficher(-623), "-6,23 €")

    def test_montants_invalides(self):
        for saisie in ["", "-1", "3,141", "12e3", "10000000", "1.2.3"]:
            with self.assertRaises(ValueError):
                centimes(saisie)

    def test_participants_invalides(self):
        for groupe in [[], ["A=1"], ["Léa=1", "léa=2"], ["=1", "B=0"],
                       ["A=2", "B"], [f"P{i}=0" for i in range(101)]]:
            with self.assertRaises(ValueError):
                lire_avances(groupe)

    def test_reste(self):
        self.assertEqual(repartir(7840, 3), [2614, 2613, 2613])

    def test_moins_de_centimes_que_de_personnes(self):
        self.assertEqual(repartir(2, 5), [1, 1, 0, 0, 0])

    def test_partage_impossible(self):
        for total, n in [(2, 0), (-1, 3), (3.4, 2)]:
            with self.assertRaises(ValueError):
                repartir(total, n)

    def test_sortie_a_trois(self):
        avances = {"Alice": 4850, "Bilal": 1990, "Chloé": 1000}
        self.assertEqual(remboursements(bilan(avances)),
                         [("Bilal", "Alice", 623), ("Chloé", "Alice", 1613)])

    def test_deux_crediteurs(self):
        self.assertEqual(remboursements(bilan({"A": 0, "B": 5, "C": 7})),
                         [("A", "B", 1), ("A", "C", 3)])

    def test_equilibre(self):
        self.assertEqual(remboursements(bilan({"A": 0, "B": 0})), [])
        self.assertIn("déjà équilibrés", resultat({"A": 120, "B": 120}))

    def test_soldes_incoherents(self):
        with self.assertRaises(ValueError):
            remboursements({"A": (100, 10), "B": (100, -5)})

    def test_execution(self):
        p = subprocess.run([sys.executable, str(SRC / "main.py")],
                           capture_output=True, text=True, check=True)
        self.assertIn("78,40", p.stdout)
        self.assertIn("Bilal verse 6,23", p.stdout)

    def test_exhaustif_petits_montants(self):
        # 6² + 6³ + 6⁴ + 6⁵ = 9 324 groupes, dont les cas sans avance.
        for n in range(2, 6):
            for valeurs in itertools.product(range(6), repeat=n):
                comptes = bilan(dict(enumerate(valeurs)))
                parts = [part for part, _ in comptes.values()]
                soldes = [solde for _, solde in comptes.values()]
                self.assertEqual(sum(parts), sum(valeurs))
                self.assertLessEqual(max(parts) - min(parts), 1)
                self.assertEqual(sum(soldes), 0)
                virements = remboursements(comptes)
                self.assertLessEqual(len(virements), n - 1)
                for payeur, destinataire, montant in virements:
                    self.assertGreater(montant, 0)
                    soldes[payeur] += montant
                    soldes[destinataire] -= montant
                self.assertEqual(soldes, [0] * n)


if __name__ == "__main__":
    unittest.main()
