"""Service principal de gestion de la médiathèque."""

from .adherent import Adherent
from .documents import Document
from .erreurs import AdherentInconnu, DocumentIndisponible, DocumentInconnu


class Mediatheque:
    def __init__(self, nom: str) -> None:
        self.nom = nom
        self._documents: dict[str, Document] = {}
        self._adherents: dict[str, Adherent] = {}
        self._prochain_numero = 1

    def ajouter_document(self, document: Document) -> None:
        if document.code in self._documents:
            raise ValueError(f"Le code {document.code} est déjà utilisé.")
        self._documents[document.code] = document

    def inscrire(self, nom: str) -> Adherent:
        numero = f"A{self._prochain_numero:03d}"
        self._prochain_numero += 1
        adherent = Adherent(nom, numero)
        self._adherents[numero] = adherent
        return adherent

    def emprunter(self, numero: str, code: str) -> Document:
        adherent = self._obtenir_adherent(numero)
        document = self._obtenir_document(code)
        if not document.disponible:
            raise DocumentIndisponible(f'Le document "{document.titre}" est déjà prêté.')

        # L'ajout vérifie la limite avant de modifier l'état du document.
        adherent._ajouter_emprunt(document)
        document._marquer_emprunte()
        return document

    def rendre(self, numero: str, code: str) -> Document:
        adherent = self._obtenir_adherent(numero)
        document = self._obtenir_document(code)
        if document not in adherent.emprunts:
            raise DocumentInconnu(
                f"Le document {code} n'est pas emprunté par l'adhérent {numero}."
            )
        adherent._retirer_emprunt(document)
        document._marquer_disponible()
        return document

    def rechercher(self, mot: str) -> list[Document]:
        mot_normalise = mot.casefold()
        return [
            document
            for document in self._documents.values()
            if mot_normalise in document.titre.casefold()
        ]

    def documents_disponibles(self) -> list[Document]:
        return [document for document in self._documents.values() if document.disponible]

    def emprunts_de(self, numero: str) -> list[Document]:
        return list(self._obtenir_adherent(numero).emprunts)

    def _obtenir_document(self, code: str) -> Document:
        try:
            return self._documents[code]
        except KeyError as erreur:
            raise DocumentInconnu(f"Document inconnu : {code}.") from erreur

    def _obtenir_adherent(self, numero: str) -> Adherent:
        try:
            return self._adherents[numero]
        except KeyError as erreur:
            raise AdherentInconnu(f"Adhérent inconnu : {numero}.") from erreur

