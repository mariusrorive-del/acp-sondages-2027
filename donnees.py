"""Données du notebook lisnard_socio.ipynb.

Toutes les valeurs sont recopiées des rapports publiés, en pourcentages ; « - » et les cases vides sont codés 0.

Sources :
- Toluna Harris Interactive pour M6, RTL et L'Express, baromètre Présidentielle 2027, vague du 2-3 décembre 2026
  (2 435 personnes, dont 2 103 inscrites) ; rappels de la vague du 18-19 novembre 2026.
- OpinionWay pour CNews, 25-26 novembre 2026 (1 020 personnes, dont 912 inscrites).
- Odoxa-Backbone pour la Presse régionale, Public Sénat et Le Nouvel Obs, 2-3 décembre 2026 (1 302 personnes,
  dont 1 202 inscrites).
"""
import numpy as np
import pandas as pd

PROX = ["LFI", "PS", "Écologistes", "Renaissance", "Horizons", "LR", "RN", "Sans préférence"]

# ----------------------------------------------------------------------------------------------------
# Toluna Harris Interactive, 2-3 déc. 2026 – intentions de vote 1er tour (p. 12)
# ----------------------------------------------------------------------------------------------------
hyp = ["Attal, Philippe, Tondelier", "Attal, Philippe", "Philippe, Tondelier",
       "Philippe", "Attal, Tondelier", "Attal"]
iv = pd.DataFrame({
    "Arthaud":       [1, 1, 1, 1, 1, 1],
    "Mélenchon":     [17, 17, 18, 18, 17, 18],
    "Roussel":       [1, 1, 1, 2, 2, 2],
    "Tondelier":     [1, np.nan, 1, np.nan, 1, np.nan],
    "Glucksmann":    [9, 10, 10, 10, 11, 11],
    "Attal":         [5, 5, np.nan, np.nan, 6, 6],
    "Philippe":      [6, 6, 8, 8, np.nan, np.nan],
    "Villepin":      [2, 2, 2, 2, 2, 2],
    "Lisnard":       [16, 16, 18, 17, 16, 17],
    "Retailleau":    [4, 4, 3, 4, 5, 4],
    "Dupont-Aignan": [1, 1, 1, 1, 1, 1],
    "Le Pen":        [31, 31, 32, 32, 33, 33],
    "Zemmour":       [5, 5, 4, 4, 4, 4],
    "Riner":         [1, 1, 1, 1, 1, 1],
}, index=pd.Index(hyp, name="Hypothèse (candidats du centre / écologistes testés)"))


# ----------------------------------------------------------------------------------------------------
# Évolution de Lisnard par vague (p. 14, 19, 24)
# ----------------------------------------------------------------------------------------------------
evol = pd.DataFrame({
    "Vague": ["19-21 oct.", "3-5 nov.", "18-19 nov.", "2-3 déc."],
    "Attal, Philippe": [np.nan, np.nan, 11, 16],
    "Philippe seul": [7, 9, 11, 18],
    "Attal seul": [8, 9, 12, 16],
}).set_index("Vague")


# ----------------------------------------------------------------------------------------------------
# Reports de voix selon le vote 2022, six hypothèses (p. 15-27)
# ----------------------------------------------------------------------------------------------------
reports_2022 = pd.DataFrame(
    {"Mélenchon 2022": [3, 2, 2, 2, 2, 2],
     "Macron 2022":    [31, 30, 36, 34, 31, 36],
     "Le Pen 2022":    [5, 7, 6, 6, 5, 4]},
    index=pd.Index(hyp, name="Hypothèse"),
)


# ----------------------------------------------------------------------------------------------------
# Électeurs Macron 2022 votant Lisnard, novembre vs décembre
# ----------------------------------------------------------------------------------------------------
macron_evol = pd.DataFrame({
    "18-19 nov.": [13, 15, 18],
    "2-3 déc.":  [31, 36, 31],
}, index=["Attal, Philippe (+ Tondelier)", "Philippe (+ Tondelier)", "Attal (+ Tondelier)"])


# ----------------------------------------------------------------------------------------------------
# Reports de voix complets, hypothèse Attal, Philippe, Tondelier (p. 15)
# ----------------------------------------------------------------------------------------------------
reports_h1 = pd.DataFrame(
    {"Mélenchon 2022": [74, 7, 0, 3, 3, 1, 3, 0],
     "Macron 2022":    [5, 13, 15, 16, 31, 7, 7, 1],
     "Le Pen 2022":    [1, 1, 2, 1, 5, 0, 89, 1]},
    index=["Mélenchon", "Glucksmann", "Attal", "Philippe", "Lisnard", "Retailleau", "Le Pen", "Zemmour"],
)


# ----------------------------------------------------------------------------------------------------
# Potentiel électoral, notes de 0 à 10 (p. 28)
# ----------------------------------------------------------------------------------------------------
potentiel = pd.DataFrame(
    [["Marine Le Pen", 51, 12, 10, 27, 4.3, 4.2],
     ["David Lisnard", 53, 21, 14, 12, 3.5, 3.0],
     ["Raphaël Glucksmann", 64, 20, 9, 7, 2.7, 2.7],
     ["Bruno Retailleau", 63, 22, 10, 5, 2.6, 2.7],
     ["Jean-Luc Mélenchon", 71, 9, 5, 15, 2.5, 2.7],
     ["Édouard Philippe", 65, 21, 9, 5, 2.5, 2.7],
     ["Gabriel Attal", 68, 20, 7, 5, 2.4, 2.5],
     ["François Hollande", 68, 19, 8, 5, 2.4, 2.3],
     ["Xavier Bertrand", 74, 19, 5, 2, 2.0, 2.0],
     ["Éric Zemmour", 77, 11, 6, 6, 2.0, 1.9],
     ["Dominique de Villepin", 74, 17, 6, 3, 2.0, 2.0],
     ["Nicolas Dupont-Aignan", 75, 17, 5, 3, 1.9, 1.8],
     ["Fabien Roussel", 76, 16, 5, 3, 1.9, 1.8],
     ["Teddy Riner", 79, 16, 4, 2, 1.7, 2.3],
     ["Marine Tondelier", 80, 13, 4, 3, 1.6, 1.7],
     ["Nathalie Arthaud", 81, 13, 3, 3, 1.5, 1.6]],
    columns=["Personnalité", "0-3", "4-6", "7-8", "9-10", "Moyenne", "Moyenne 18-19 nov."],
).set_index("Personnalité")


# ----------------------------------------------------------------------------------------------------
# Pronostic de victoire selon la proximité partisane (p. 29) ; cases vides codées 0
# ----------------------------------------------------------------------------------------------------
pronostic = pd.DataFrame(
    [[43, 46, 9, 18, 18, 19, 21, 31, 91, 39],
     [17, 19, 79, 20, 28, 6, 0, 3, 2, 12],
     [16, 6, 1, 10, 26, 27, 23, 45, 5, 24],
     [6, 10, 4, 10, 5, 15, 42, 6, 1, 7],
     [5, 5, 0, 32, 3, 2, 1, 1, 0, 4],
     [4, 1, 2, 3, 5, 23, 9, 4, 1, 4]],
    index=["Le Pen", "Mélenchon", "Lisnard", "Philippe", "Glucksmann", "Attal"],
    columns=["Ensemble", "Rappel 18-19 nov."] + PROX,
)


# ----------------------------------------------------------------------------------------------------
# Second tour (p. 31-35)
# ----------------------------------------------------------------------------------------------------
second_tour = pd.DataFrame(
    {"Le Pen": [69, 50], "Adversaire": [31, 50], "Évol. Le Pen vs 18-19 nov.": [4, np.nan]},
    index=["Le Pen / Mélenchon", "Le Pen / Lisnard"],
)


# ----------------------------------------------------------------------------------------------------
# Reports au second tour (p. 34 et 36)
# ----------------------------------------------------------------------------------------------------
_cols = ["Mélenchon", "Glucksmann", "Attal", "Philippe", "Lisnard", "Retailleau", "Le Pen"]
reports_lp_lis = pd.DataFrame(
    [[27, 55, 50, 56, 98, 52, 3],
     [5, 5, 15, 21, 2, 23, 95],
     [68, 40, 35, 23, 0, 25, 2]],
    index=["Lisnard", "Le Pen", "Blanc, nul, abstention"], columns=_cols,
).T.rename_axis("Vote 1er tour 2027")
reports_lp_jlm = pd.DataFrame(
    [[93, 29, 16, 5, 4, 4, 2],
     [2, 10, 23, 37, 61, 46, 98],
     [5, 61, 61, 58, 35, 50, 2]],
    index=["Mélenchon", "Le Pen", "Blanc, nul, abstention"], columns=_cols,
).T.rename_axis("Vote 1er tour 2027")


# ----------------------------------------------------------------------------------------------------
# Dynamique perçue dans les sondages (p. 46-48)
# ----------------------------------------------------------------------------------------------------
dynamique = pd.DataFrame(
    {"Plutôt progresser": [47, 45, 31, 21, 16, 16, 15],
     "Plutôt stagner":    [28, 26, 31, 37, 40, 33, 35],
     "Plutôt baisser":    [24, 28, 37, 41, 43, 50, 49]},
    index=["Le Pen", "Lisnard", "Mélenchon", "Glucksmann", "Retailleau", "Philippe", "Attal"],
)
dyn_prox = pd.DataFrame(
    {"Plutôt progresser": [19, 40, 47, 53, 56, 81, 44, 42],
     "Plutôt baisser":    [46, 34, 29, 21, 15, 9, 30, 26]},
    index=PROX,
).rename_axis("Proximité (avis sur Lisnard)")


# ----------------------------------------------------------------------------------------------------
# Effet attendu de l'élection sur le pays (p. 50)
# ----------------------------------------------------------------------------------------------------
effet = pd.DataFrame(
    {"Bon sens":         [40, 34, 23, 22, 21, 20, 19],
     "Ne changerait rien": [16, 35, 39, 15, 39, 41, 40],
     "Mauvais sens":     [43, 30, 37, 62, 39, 38, 40]},
    index=["Le Pen", "Lisnard", "Retailleau", "Mélenchon", "Glucksmann", "Philippe", "Attal"],
)


# ----------------------------------------------------------------------------------------------------
# Effet attendu, détail par proximité (p. 51-52)
# ----------------------------------------------------------------------------------------------------
effet_prox = pd.DataFrame(
    {"Lisnard – bon sens":     [9, 16, 37, 54, 53, 77, 32, 30],
     "Lisnard – mauvais sens": [54, 42, 35, 21, 16, 9, 30, 25],
     "Le Pen – bon sens":      [9, 11, 12, 8, 21, 46, 94, 25],
     "Le Pen – mauvais sens":  [78, 74, 80, 72, 67, 39, 3, 43]},
    index=PROX,
)


# ----------------------------------------------------------------------------------------------------
# Souhait de candidature – vague du 18-19 nov. 2026 (p. 37-39)
# ----------------------------------------------------------------------------------------------------
# Question non reposée en décembre ; le rapport ne donne que le top 5 par proximité
souhait = pd.DataFrame(
    {"% souhaitant sa candidature": [38, 54, 71, 34],
     "Rang": ["4e ex aequo / 23", "4e", "2e", "3e"]},
    index=["Ensemble", "Renaissance", "LR", "RN"],
)


# ----------------------------------------------------------------------------------------------------
# Tableaux 14 candidats × 8 proximités et indicateurs nationaux (ACP, p. 28, 46-52)
# ----------------------------------------------------------------------------------------------------
CAND = ["Le Pen", "Lisnard", "Mélenchon", "Glucksmann", "Retailleau", "Philippe", "Attal",
        "Villepin", "Zemmour", "Riner", "Dupont-Aignan", "Roussel", "Tondelier", "Arthaud"]

def _tableau(lignes):
    """dict candidat -> [LFI, PS, Écologistes, Renaissance, Horizons, LR, RN, Sans préférence]"""
    return pd.DataFrame.from_dict(lignes, orient="index", columns=PROX).loc[CAND]

# p. 51 – son élection ferait évoluer le pays « dans le bon sens »
bon = _tableau({
    "Le Pen": [9, 11, 12, 8, 21, 46, 94, 25],        "Lisnard": [9, 16, 37, 54, 53, 77, 32, 30],
    "Retailleau": [9, 10, 20, 22, 31, 66, 22, 17],   "Mélenchon": [86, 27, 28, 9, 2, 5, 4, 14],
    "Glucksmann": [20, 60, 38, 31, 23, 16, 6, 15],   "Philippe": [9, 24, 26, 59, 84, 35, 7, 17],
    "Attal": [13, 18, 12, 76, 48, 27, 8, 16],        "Zemmour": [3, 5, 3, 2, 1, 26, 34, 8],
    "Villepin": [23, 24, 19, 26, 11, 16, 6, 11],     "Dupont-Aignan": [7, 6, 14, 8, 7, 19, 19, 8],
    "Roussel": [18, 26, 23, 10, 1, 9, 3, 9],         "Riner": [12, 14, 19, 13, 1, 12, 9, 11],
    "Tondelier": [24, 22, 38, 8, 5, 5, 3, 7],        "Arthaud": [17, 13, 22, 5, 1, 4, 3, 6],
})
# p. 52 – « dans le mauvais sens »
mauvais = _tableau({
    "Mélenchon": [5, 55, 50, 73, 86, 89, 85, 59],    "Zemmour": [81, 83, 84, 76, 89, 57, 41, 61],
    "Tondelier": [31, 43, 16, 58, 71, 73, 65, 47],   "Arthaud": [32, 35, 25, 58, 73, 75, 59, 44],
    "Roussel": [34, 26, 32, 52, 68, 68, 59, 38],     "Riner": [52, 45, 36, 44, 67, 54, 54, 40],
    "Dupont-Aignan": [53, 62, 54, 56, 52, 45, 40, 44], "Le Pen": [78, 74, 80, 72, 67, 39, 3, 43],
    "Attal": [51, 43, 42, 7, 13, 36, 52, 33],        "Glucksmann": [42, 13, 28, 20, 24, 45, 56, 33],
    "Villepin": [32, 32, 38, 31, 29, 42, 51, 34],    "Philippe": [51, 34, 36, 13, 2, 26, 52, 29],
    "Retailleau": [58, 53, 41, 24, 21, 15, 35, 34],  "Lisnard": [54, 42, 35, 21, 16, 9, 30, 25],
})
# p. 47 – va « plutôt progresser » dans les sondages
progresser = _tableau({
    "Le Pen": [25, 28, 43, 28, 28, 39, 90, 36],      "Lisnard": [19, 40, 47, 53, 56, 81, 44, 42],
    "Mélenchon": [84, 40, 47, 22, 16, 23, 12, 25],   "Glucksmann": [15, 52, 33, 31, 19, 20, 8, 16],
    "Retailleau": [9, 14, 14, 18, 18, 31, 14, 11],   "Philippe": [15, 22, 24, 37, 43, 19, 8, 13],
    "Attal": [13, 14, 22, 46, 29, 17, 9, 13],        "Villepin": [24, 28, 13, 14, 2, 9, 3, 12],
    "Zemmour": [6, 6, 15, 4, 3, 12, 20, 8],          "Riner": [14, 11, 16, 21, 7, 16, 9, 14],
    "Dupont-Aignan": [9, 5, 15, 3, 3, 7, 9, 6],      "Roussel": [14, 10, 15, 6, 0, 5, 3, 7],
    "Tondelier": [18, 8, 31, 8, 1, 4, 4, 6],         "Arthaud": [12, 6, 13, 7, 7, 5, 2, 6],
})
# p. 48 – va « plutôt baisser »
baisser = _tableau({
    "Riner": [62, 57, 50, 57, 74, 61, 63, 51],       "Tondelier": [43, 56, 36, 54, 69, 71, 67, 55],
    "Zemmour": [67, 62, 60, 63, 69, 53, 45, 54],     "Arthaud": [43, 49, 36, 51, 59, 60, 60, 48],
    "Philippe": [51, 41, 47, 31, 31, 55, 61, 45],    "Attal": [54, 49, 43, 19, 36, 53, 57, 45],
    "Villepin": [38, 38, 44, 41, 43, 53, 62, 43],    "Roussel": [46, 37, 39, 54, 49, 50, 58, 44],
    "Dupont-Aignan": [46, 52, 42, 46, 55, 42, 51, 45], "Retailleau": [52, 52, 39, 38, 37, 34, 46, 41],
    "Glucksmann": [47, 23, 26, 31, 41, 43, 54, 37],  "Mélenchon": [6, 35, 28, 42, 45, 38, 53, 36],
    "Lisnard": [46, 34, 29, 21, 15, 9, 30, 26],      "Le Pen": [52, 44, 26, 32, 26, 22, 1, 25],
})

# Indicateurs nationaux (ensemble des répondants) – p. 28, 46, 50
nat = pd.DataFrame.from_dict({
    #                 pot 0-3 4-6 7-8 9-10 moy | bon rien mauv | prog stag bais
    "Le Pen":        [51, 12, 10, 27, 4.3, 40, 16, 43, 47, 28, 24],
    "Lisnard":       [53, 21, 14, 12, 3.5, 34, 35, 30, 45, 26, 28],
    "Mélenchon":     [71, 9, 5, 15, 2.5, 22, 15, 62, 31, 31, 37],
    "Glucksmann":    [64, 20, 9, 7, 2.7, 21, 39, 39, 21, 37, 41],
    "Retailleau":    [63, 22, 10, 5, 2.6, 23, 39, 37, 16, 40, 43],
    "Philippe":      [65, 21, 9, 5, 2.5, 20, 41, 38, 16, 33, 50],
    "Attal":         [68, 20, 7, 5, 2.4, 19, 40, 40, 15, 35, 49],
    "Villepin":      [74, 17, 6, 3, 2.0, 15, 45, 39, 13, 38, 48],
    "Zemmour":       [77, 11, 6, 6, 2.0, 17, 21, 61, 13, 33, 53],
    "Riner":         [79, 16, 4, 2, 1.7, 11, 41, 47, 13, 28, 58],
    "Dupont-Aignan": [75, 17, 5, 3, 1.9, 14, 39, 46, 9, 44, 46],
    "Roussel":       [76, 16, 5, 3, 1.9, 12, 40, 47, 9, 42, 48],
    "Tondelier":     [80, 13, 4, 3, 1.6, 11, 35, 53, 8, 33, 58],
    "Arthaud":       [81, 13, 3, 3, 1.5, 8, 41, 50, 6, 42, 51],
}, orient="index", columns=["Note 0-3", "Note 4-6", "Note 7-8", "Note 9-10", "Note moyenne",
                            "Bon sens", "Ne changerait rien", "Mauvais sens",
                            "Progresser", "Stagner", "Baisser"]).loc[CAND]

# Variable supplémentaire : intention de vote, hypothèse Attal, Philippe, Tondelier (p. 12)
IV = iv.loc["Attal, Philippe, Tondelier"].reindex(CAND).rename("Intention de vote")

# Contrôle : chaque ligne bon + mauvais ≤ 100 dans chaque proximité
assert ((bon + mauvais) <= 101).all().all() and ((progresser + baisser) <= 101).all().all()


# ----------------------------------------------------------------------------------------------------
# OpinionWay pour CNews, 25-26 nov. 2026 – 1er tour par sous-groupe (p. 9-11)
# ----------------------------------------------------------------------------------------------------
CAND_OW = ['Le Pen', 'Mélenchon', 'Lisnard', 'Glucksmann', 'Philippe', 'Attal', 'Retailleau', 'Zemmour', 'Villepin', 'Tondelier', 'Roussel', 'Arthaud', 'Dupont-Aignan', 'Riner']
ow_brut = [
    ('Ensemble (Référence nationale)', 'Ensemble', [33, 16, 12, 10, 8, 4, 4, 3, 2, 1, 2, 1, 2, 2]),
    ('Hommes', 'Sexe', [32, 13, 12, 12, 9, 3, 3, 3, 2, 1, 3, 1, 3, 3]),
    ('Femmes', 'Sexe', [34, 19, 12, 8, 7, 5, 5, 3, 2, 1, 1, 1, 1, 1]),
    ('18-24 ans', 'Age', [12, 50, 18, 0, 6, 0, 4, 0, 3, 4, 1, 0, 0, 2]),
    ('25-34 ans', 'Age', [33, 27, 5, 7, 6, 3, 2, 11, 1, 1, 2, 1, 0, 1]),
    ('35-49 ans', 'Age', [39, 18, 10, 8, 6, 4, 2, 3, 4, 1, 1, 1, 1, 2]),
    ('50-64 ans', 'Age', [39, 11, 10, 12, 8, 2, 5, 1, 1, 1, 3, 2, 2, 3]),
    ('65 ans et plus', 'Age', [28, 5, 18, 13, 12, 7, 6, 2, 2, 0, 2, 0, 4, 1]),
    ('CSP+ (Cadres, prof. intermédiaires)', 'CSP', [30, 19, 10, 8, 8, 5, 4, 2, 3, 2, 1, 3, 1, 4]),
    ('CSP- (Employés, ouvriers)', 'CSP', [43, 20, 6, 10, 5, 1, 3, 4, 2, 0, 4, 0, 1, 1]),
    ('Inactifs (dont retraités)', 'CSP', [29, 10, 18, 11, 10, 5, 5, 3, 2, 1, 2, 0, 3, 1]),
    ('Vote 1er tour 2022 - Jean-Luc Mélenchon', 'Vote_2022', [5.1, 63.3, 2.0, 16.3, 2.0, 0.0, 0.0, 1.0, 4.1, 0.0, 2.0, 3.1, 1.0, 0.0]),
    ('Vote 1er tour 2022 - Emmanuel Macron', 'Vote_2022', [16.7, 2.1, 20.8, 15.6, 26.0, 13.5, 3.1, 0.0, 1.0, 0.0, 0.0, 0.0, 0.0, 1.0]),
    ('Vote 1er tour 2022 - Valérie Pécresse', 'Vote_2022', [22.2, 5.1, 27.3, 2.0, 10.1, 1.0, 32.3, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]),
    ('Vote 1er tour 2022 - Éric Zemmour', 'Vote_2022', [47.5, 0.0, 27.3, 0.0, 0.0, 0.0, 0.0, 25.3, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]),
    ('Vote 1er tour 2022 - Marine Le Pen', 'Vote_2022', [85.9, 1.0, 5.1, 0.0, 0.0, 0.0, 2.0, 2.0, 1.0, 0.0, 0.0, 0.0, 3.0, 0.0]),
    ('Abstention 1er tour 2022', 'Vote_2022', [35.9, 15.6, 12.5, 9.4, 6.2, 3.1, 4.7, 3.1, 3.1, 1.6, 1.6, 0.0, 0.0, 3.1]),
    ('Proximité LFI', 'Proximite', [1.0, 87.8, 0.0, 1.0, 0.0, 0.0, 0.0, 7.1, 2.0, 1.0, 0.0, 0.0, 0.0, 0.0]),
    ('Proximité PS', 'Proximite', [2.2, 12.0, 1.1, 67.4, 2.2, 3.3, 0.0, 2.2, 1.1, 0.0, 6.5, 0.0, 0.0, 2.2]),
    ('Proximité Majorité présidentielle', 'Proximite', [9.3, 0.0, 6.2, 4.1, 47.4, 24.7, 0.0, 0.0, 3.1, 1.0, 2.1, 0.0, 2.1, 0.0]),
    ('Proximité LR', 'Proximite', [16.3, 0.0, 44.9, 0.0, 7.1, 2.0, 29.6, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]),
    ('Proximité RN', 'Proximite', [86.7, 1.0, 8.2, 0.0, 0.0, 0.0, 0.0, 2.0, 0.0, 0.0, 1.0, 0.0, 1.0, 0.0]),
    ('Sans préférence partisane', 'Proximite', [29.4, 8.8, 14.7, 11.8, 8.8, 2.9, 5.9, 1.5, 4.4, 1.5, 0.0, 1.5, 2.9, 5.9])
]
ow = pd.DataFrame([v for _, _, v in ow_brut], index=[g for g, _, _ in ow_brut], columns=CAND_OW)
ow_cat = pd.Series([c for _, c, _ in ow_brut], index=ow.index, name="Catégorie")
assert (ow.sum(axis=1).sub(100).abs() <= 0.3).all()  # chaque ligne fait 100 % des exprimés


# ----------------------------------------------------------------------------------------------------
# Odoxa, 2-3 déc. 2026 – second tour Lisnard / Le Pen par profil (p. 23)
# ----------------------------------------------------------------------------------------------------
odoxa = pd.DataFrame([
    ("Sexe", "Hommes", 53), ("Sexe", "Femmes", 53),
    ("Âge", "18-24 ans", 71), ("Âge", "25-34 ans", 53), ("Âge", "35-49 ans", 44), ("Âge", "50-64 ans", 46),
    ("Âge", "65 ans et plus", 62),
    ("Habitat", "Communes rurales", 46), ("Habitat", "Petites villes", 43), ("Habitat", "Villes moyennes", 48),
    ("Habitat", "Métropoles", 59), ("Habitat", "Agglomération parisienne", 66),
    ("Activité", "CSP+", 55), ("Activité", "Cadres", 60), ("Activité", "Prof. intermédiaires", 50),
    ("Activité", "CSP- (employés, ouvriers)", 44), ("Activité", "Retraités", 59), ("Activité", "Élèves, étudiants", 79),
    ("Statut", "Salariés du privé", 48), ("Statut", "Salariés du public", 50), ("Statut", "Indépendants", 60),
    ("Statut", "Inactifs", 60),
], columns=["Catégorie", "Profil", "Lisnard (%)"]).set_index("Profil")
