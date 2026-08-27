"""Gestion d'un adhérent et de ses emprunts."""

from .documents import Document
from .erreurs import TropDEmprunts


class Adherent:
    LIMITE_EMPRUNTS = 3

    def __init__(self, nom: str, numero: str) -> None:
        self.nom = nom
        self.numero = numero
        self._emprunts: list[Document] = []

    @property
    def emprunts(self) -> tuple[Document, ...]:
        """Expose une vue non modifiable des emprunts en cours."""
        return tuple(self._emprunts)

    def _ajouter_emprunt(self, document: Document) -> None:
        if len(self) >= self.LIMITE_EMPRUNTS:
            raise TropDEmprunts(
                f"{self.nom} a déjà {self.LIMITE_EMPRUNTS} documents en prêt."
            )
        self._emprunts.append(document)

    def _retirer_emprunt(self, document: Document) -> None:
        self._emprunts.remove(document)

    def __len__(self) -> int:
        return len(self._emprunts)

    def __str__(self) -> str:
        return f"{self.nom} ({self.numero}) - {len(self)} emprunt(s)"

