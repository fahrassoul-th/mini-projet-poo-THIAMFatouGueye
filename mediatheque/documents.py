"""Documents disponibles dans la médiathèque."""

from abc import ABC, abstractmethod


class Document(ABC):
    """Classe abstraite représentant un document empruntable."""

    def __init__(self, titre: str, annee: int, code: str) -> None:
        if not titre.strip() or not code.strip():
            raise ValueError("Le titre et le code sont obligatoires.")
        self._titre = titre.strip()
        self.annee = annee
        self._code = code.strip()
        self._disponible = True

    @property
    def titre(self) -> str:
        return self._titre

    @property
    def code(self) -> str:
        return self._code

    @property
    def disponible(self) -> bool:
        return self._disponible

    def _marquer_emprunte(self) -> None:
        self._disponible = False

    def _marquer_disponible(self) -> None:
        self._disponible = True

    @abstractmethod
    def duree_pret(self) -> int:
        """Retourne la durée maximale du prêt, en jours."""

    def __str__(self) -> str:
        etat = "disponible" if self.disponible else "indisponible"
        return f'"{self.titre}" ({self.annee}) [{self.code}] - {etat}'

    def __eq__(self, autre: object) -> bool:
        if not isinstance(autre, Document):
            return NotImplemented
        return self.code == autre.code

    def __hash__(self) -> int:
        return hash(self.code)


class Livre(Document):
    def __init__(
        self, titre: str, annee: int, code: str, *, auteur: str, nb_pages: int
    ) -> None:
        super().__init__(titre, annee, code)
        self.auteur = auteur
        self.nb_pages = nb_pages

    def duree_pret(self) -> int:
        return 21

    def __str__(self) -> str:
        return f"Livre {super().__str__()} par {self.auteur} - prêt de {self.duree_pret()} jours"


class DVD(Document):
    def __init__(
        self,
        titre: str,
        annee: int,
        code: str,
        *,
        realisateur: str,
        duree_min: int,
    ) -> None:
        super().__init__(titre, annee, code)
        self.realisateur = realisateur
        self.duree_min = duree_min

    def duree_pret(self) -> int:
        return 7

    def __str__(self) -> str:
        return (
            f"DVD {super().__str__()} réalisé par {self.realisateur}, "
            f"{self.duree_min} min - prêt de {self.duree_pret()} jours"
        )

