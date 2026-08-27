"""Exceptions métier de la médiathèque."""


class MediathequeError(Exception):
    """Classe de base de toutes les erreurs métier."""


class DocumentIndisponible(MediathequeError):
    """Le document demandé est déjà emprunté."""


class TropDEmprunts(MediathequeError):
    """L'adhérent a atteint la limite de trois emprunts."""


class DocumentInconnu(MediathequeError):
    """Aucun document ne correspond au code demandé."""


class AdherentInconnu(MediathequeError):
    """Aucun adhérent ne correspond au numéro demandé."""

