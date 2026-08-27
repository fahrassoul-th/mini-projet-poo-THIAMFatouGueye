import unittest

from mediatheque import (
    DVD,
    DocumentIndisponible,
    Livre,
    Mediatheque,
    TropDEmprunts,
)


def creer_livre(code: str = "L001", titre: str = "L'Aventure ambiguë") -> Livre:
    return Livre(titre, 1961, code, auteur="Cheikh Hamidou Kane", nb_pages=191)


class TestMediatheque(unittest.TestCase):
    def test_un_livre_prete_devient_indisponible(self) -> None:
        media = Mediatheque("Test")
        livre = creer_livre()
        media.ajouter_document(livre)
        awa = media.inscrire("Awa")

        media.emprunter(awa.numero, livre.code)

        self.assertFalse(livre.disponible)

    def test_emprunter_un_document_deja_prete_leve_une_exception(self) -> None:
        media = Mediatheque("Test")
        livre = creer_livre()
        media.ajouter_document(livre)
        awa = media.inscrire("Awa")
        ali = media.inscrire("Ali")
        media.emprunter(awa.numero, livre.code)

        with self.assertRaises(DocumentIndisponible):
            media.emprunter(ali.numero, livre.code)

    def test_un_quatrieme_emprunt_est_refuse(self) -> None:
        media = Mediatheque("Test")
        awa = media.inscrire("Awa")
        livres = [creer_livre(f"L{i:03d}", f"Titre {i}") for i in range(1, 5)]
        for livre in livres:
            media.ajouter_document(livre)
        for livre in livres[:3]:
            media.emprunter(awa.numero, livre.code)

        with self.assertRaises(TropDEmprunts):
            media.emprunter(awa.numero, livres[3].code)
        self.assertTrue(livres[3].disponible)

    def test_rendre_un_document_le_remet_en_circulation(self) -> None:
        media = Mediatheque("Test")
        livre = creer_livre()
        media.ajouter_document(livre)
        awa = media.inscrire("Awa")
        media.emprunter(awa.numero, livre.code)

        media.rendre(awa.numero, livre.code)

        self.assertTrue(livre.disponible)
        self.assertEqual(len(awa), 0)

    def test_duree_des_prets_depend_du_type_de_document(self) -> None:
        livre = creer_livre()
        dvd = DVD(
            "Camp de Thiaroye",
            1988,
            "D001",
            realisateur="Sembène Ousmane",
            duree_min=147,
        )

        self.assertEqual(livre.duree_pret(), 21)
        self.assertEqual(dvd.duree_pret(), 7)

    def test_rechercher_est_insensible_a_la_casse(self) -> None:
        media = Mediatheque("Test")
        livre = creer_livre()
        media.ajouter_document(livre)

        self.assertEqual(media.rechercher("aventure"), [livre])

    def test_le_polymorphisme_produit_un_affichage_adapte(self) -> None:
        documents = [
            creer_livre(),
            DVD(
                "Camp de Thiaroye",
                1988,
                "D001",
                realisateur="Sembène Ousmane",
                duree_min=147,
            ),
        ]

        affichages = [str(document) for document in documents]

        self.assertTrue(affichages[0].startswith("Livre"))
        self.assertTrue(affichages[1].startswith("DVD"))


if __name__ == "__main__":
    unittest.main()
