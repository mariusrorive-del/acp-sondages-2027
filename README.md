# Sondages de la présidentielle 2027 : le cas David Lisnard

Un notebook d'analyse de données sur les sondages publiés en novembre et décembre 2026 : où se situe David Lisnard dans l'opinion, et que montrent des analyses en composantes principales (ACP) sur les tableaux des instituts.

Toutes les données sont des pourcentages publics, recopiés à la main depuis les rapports des instituts dans [`donnees.py`](donnees.py).

## Sources

| Institut | Commanditaires | Terrain | Échantillon |
|---|---|---|---|
| Toluna Harris Interactive | M6, RTL, L'Express | 2-3 décembre 2026 (rappels du 18-19 novembre) | 2 435 personnes, dont 2 103 inscrites |
| OpinionWay | CNews | 25-26 novembre 2026 | 1 020 personnes, dont 912 inscrites |
| Odoxa-Backbone | Presse régionale, Public Sénat, Le Nouvel Obs | 2-3 décembre 2026 | 1 302 personnes, dont 1 202 inscrites |

## Contenu

**Partie I : les chiffres de Harris Interactive.** Intentions de vote au premier tour dans six hypothèses, évolution depuis octobre, reports de voix selon le vote de 2022, potentiel électoral, pronostic de victoire, second tour face à Marine Le Pen, effet attendu de l'élection sur le pays.

**Partie II : quatre ACP sur les tableaux 14 candidats × 8 proximités partisanes.**

| ACP | Individus | Variables actives |
|---|---|---|
| A | 14 candidats | « son élection ferait évoluer le pays dans le bon sens », par proximité |
| B | 14 candidats | 4 questions × 8 proximités (32 variables) |
| C | 14 candidats | 11 indicateurs nationaux |
| D | 8 proximités | jugement sur les 14 candidats |

**Partie III : les données socio-démographiques.** Profil du vote Lisnard par sexe, âge et statut (OpinionWay), ACP des sous-groupes avec les électorats de 2022 projetés en individus supplémentaires, puis second tour Lisnard / Le Pen par profil (Odoxa).

![ACP A : les candidats et les proximités partisanes dans le plan 1-2](figures/acp_candidats.png)

## Ce que montrent les ACP

- Les quatre analyses font apparaître la même structure : un axe gauche-droite, et un axe qui oppose le bloc central au RN.
- Lisnard occupe une position qu'aucun autre candidat n'occupe : à droite sur le premier axe, comme Le Pen et Retailleau, et du côté du bloc central sur le second, comme Philippe et Attal.
- Il contribue à lui seul 32 % de l'inertie du premier axe de l'ACP A. Pour vérifier que ce n'est pas un effet de son propre poids, l'ACP est refaite sans lui, puis il est projeté en individu supplémentaire : il reste au-delà de tous les autres candidats.
- Dans l'ACP C, l'intention de vote est corrélée à 0,92 avec le premier axe, un facteur de taille.

![Électorats de 2022 et proximités partisanes projetés sur les axes des sous-groupes socio-démographiques](figures/electorats.png)

## Méthode

L'ACP est codée à la main dans [`acp.py`](acp.py) : variables centrées-réduites (écart-type de population), décomposition en valeurs singulières, mêmes conventions que `FactoMineR::PCA`. La classe calcule coordonnées, contributions et cos², et gère les individus et variables quantitatives supplémentaires.

## Limites

- 14 individus et une seule vague par ACP : l'analyse est descriptive.
- Les pourcentages publiés sont arrondis à l'unité, et les effectifs des proximités partisanes ne sont pas publiés.
- Certains sous-groupes sont petits (18-24 ans, électeurs Pécresse et Zemmour 2022) : la marge d'erreur y dépasse souvent ± 8 points.
- Aucun institut ne publie le diplôme, et la taille d'agglomération n'est publiée que pour le second tour (Odoxa).

## Lancer le notebook

```
pip install -r requirements.txt
jupyter notebook lisnard_socio.ipynb
```

Testé avec Python 3.13, NumPy 2.5, pandas 3.0 et Matplotlib 3.11.
