"""Démonstration de la médiathèque."""

from mediatheque import DVD, Livre, Mediatheque, DocumentIndisponible


def main() -> None:
    mediatheque = Mediatheque("Médiathèque de Dakar")
    mediatheque.ajouter_document(
        Livre(
            "L'Aventure ambiguë",
            1961,
            "L001",
            auteur="Cheikh Hamidou Kane",
            nb_pages=191,
        )
    )
    mediatheque.ajouter_document(
        DVD(
            "Camp de Thiaroye",
            1988,
            "D001",
            realisateur="Sembène Ousmane",
            duree_min=147,
        )
    )

    awa = mediatheque.inscrire("Awa Diop")
    pret = mediatheque.emprunter(awa.numero, "L001")
    print(pret)
    print(f"Nombre d'emprunts d'Awa : {len(awa)}")

    try:
        mediatheque.emprunter(awa.numero, "L001")
    except DocumentIndisponible as erreur:
        print("Impossible :", erreur)

    print("\nDocuments disponibles :")
    for document in mediatheque.documents_disponibles():
        print(document)


if __name__ == "__main__":
    main()

