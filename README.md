# Mini-projet POO - Une médiathèque en Python

Ce projet simule une petite médiathèque afin de mettre en pratique l'encapsulation, l'héritage, le polymorphisme et l'abstraction en Python.

## Arborescence du projet

```text
mini-projet-poo/
├── mediatheque/          # Classes métier et exceptions
├── tests/                # Tests automatisés
├── main.py               # Programme de démonstration
├── README.md             # Documentation du projet
└── .gitignore
```

## Prérequis

- Python 3.10 ou plus récent
- `pytest` uniquement pour exécuter les tests

## Lancer la démonstration

```bash
python main.py
```

Exemple de sortie :

```text
Livre "L'Aventure ambiguë" (1961) [L001] - indisponible par Cheikh Hamidou Kane - prêt de 21 jours
Nombre d'emprunts d'Awa : 1
Impossible : Le document "L'Aventure ambiguë" est déjà prêté.

Documents disponibles :
DVD "Camp de Thiaroye" (1988) [D001] - disponible réalisé par Sembène Ousmane, 147 min - prêt de 7 jours
```

## Lancer les tests

```bash
pytest -q
```

Sans installation de `pytest`, les mêmes tests peuvent être lancés avec :

```bash
python -m unittest discover -s tests -v
```

## Auteur

Nom : Fatou Gueye THIAM
