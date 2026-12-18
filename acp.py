import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

BLEU = "#4aa3f0"   # couleur Lisnard
GRIS = "#b8b8b8"

class ACP:
    """ACP normée : X (individus × variables), variables quantitatives supplémentaires optionnelles."""

    def __init__(self, X, quanti_sup=None, ind_sup=None, reduire=True):
        if ind_sup is not None:  # individus supplémentaires : retirés du calcul, projetés ensuite
            ind_sup = list(ind_sup)
            X_sup, X = X.loc[ind_sup].astype(float), X.drop(index=ind_sup)
            if quanti_sup is not None:
                quanti_sup = pd.DataFrame(quanti_sup).drop(index=ind_sup)
        self.X = X.astype(float)
        n = len(X)
        mu, sd = self.X.mean(), self.X.std(ddof=0)
        Z = (self.X - mu) / (sd if reduire else 1)
        U, s, Vt = np.linalg.svd(Z.values / np.sqrt(n), full_matrices=False)
        k = int((s > 1e-10).sum())
        self.vp = s[:k] ** 2
        noms = [f"F{i+1}" for i in range(k)]
        # signe : la plus forte coordonnée de variable positive sur chaque axe
        sg = np.sign(Vt[:k][np.arange(k), np.abs(Vt[:k]).argmax(axis=1)])
        V = (Vt[:k] * sg[:, None]).T
        self.ind = pd.DataFrame(Z.values @ V, index=X.index, columns=noms)
        self.var = pd.DataFrame(V * np.sqrt(self.vp), index=X.columns, columns=noms)  # corrélations
        self.ctr_ind = self.ind ** 2 / (n * self.vp) * 100
        self.cos2_ind = self.ind ** 2 / (self.ind ** 2).sum(axis=1).values[:, None]
        self.ctr_var = self.var ** 2 / self.vp * 100
        self.cos2_var = self.var ** 2
        self.ind_sup = None
        if ind_sup is not None:
            Zs = (X_sup - mu) / (sd if reduire else 1)
            self.ind_sup = pd.DataFrame(Zs.values @ V, index=X_sup.index, columns=noms)
        self.sup = None
        if quanti_sup is not None:
            qs = pd.DataFrame(quanti_sup)
            self.sup = pd.DataFrame({c: [np.corrcoef(qs[c], self.ind[f])[0, 1] for f in noms] for c in qs},
                                    index=noms).T

    def valeurs_propres(self):
        return pd.DataFrame({"Valeur propre": self.vp,
                             "% inertie": 100 * self.vp / self.vp.sum(),
                             "% cumulé": 100 * self.vp.cumsum() / self.vp.sum()},
                            index=self.ind.columns)

    def eboulis(self, ax=None, titre=""):
        ax = ax or plt.subplots(figsize=(5, 3))[1]
        p = 100 * self.vp / self.vp.sum()
        m = min(len(p), 8)
        ax.bar(range(1, m + 1), p[:m], color=[BLEU] * 2 + [GRIS] * (m - 2))
        ax.axhline(100 / len(self.vp) if len(self.vp) else 0, color="k", lw=0.6, ls=":")
        for i, v in enumerate(p[:m]):
            ax.text(i + 1, v + 1, f"{v:.0f}", ha="center", fontsize=8)
        ax.set_xlabel("Axe"); ax.set_ylabel("% d'inertie"); ax.set_title(titre or "Éboulis des valeurs propres")
        return ax

    def plan(self, a=1, b=2, ax=None, titre="", couleur=None):
        ax = ax or plt.subplots(figsize=(7, 6))[1]
        fa, fb = f"F{a}", f"F{b}"
        couleur = couleur or {}
        for nom, (x, y) in self.ind[[fa, fb]].iterrows():
            c = couleur.get(nom, BLEU if nom == "Lisnard" else "#555555")
            ax.scatter(x, y, color=c, s=60 if nom == "Lisnard" else 30, zorder=3)
            ax.annotate(nom, (x, y), xytext=(4, 4), textcoords="offset points", fontsize=8.5,
                        color=c, fontweight="bold" if nom == "Lisnard" else "normal")
        if self.ind_sup is not None:
            for nom, (x, y) in self.ind_sup[[fa, fb]].iterrows():
                ax.scatter(x, y, facecolor="white", edgecolor=BLEU, s=70, lw=1.5, zorder=3)
                ax.annotate(f"{nom} (sup.)", (x, y), xytext=(4, 4), textcoords="offset points",
                            fontsize=8.5, color=BLEU, fontweight="bold")
        ax.axhline(0, color="k", lw=0.5); ax.axvline(0, color="k", lw=0.5)
        p = 100 * self.vp / self.vp.sum()
        ax.set_xlabel(f"{fa} ({p[a-1]:.1f} %)"); ax.set_ylabel(f"{fb} ({p[b-1]:.1f} %)")
        ax.set_title(titre or f"Plan factoriel {a}-{b}")
        return ax

    def cercle(self, a=1, b=2, ax=None, titre="", couleurs=None, etiquettes=True):
        ax = ax or plt.subplots(figsize=(6, 6))[1]
        fa, fb = f"F{a}", f"F{b}"
        ax.add_patch(plt.Circle((0, 0), 1, fill=False, color="k", lw=0.6))
        couleurs = couleurs or {}
        for nom, (x, y) in self.var[[fa, fb]].iterrows():
            c = couleurs.get(nom, "#1f5fa8")
            ax.arrow(0, 0, x, y, color=c, head_width=0.025, length_includes_head=True, lw=0.8)
            if etiquettes:
                ax.text(x * 1.08, y * 1.08, nom, fontsize=7.5, color=c,
                        ha="left" if x >= 0 else "right", va="center")
        if self.sup is not None:
            for nom, (x, y) in self.sup[[fa, fb]].iterrows():
                ax.arrow(0, 0, x, y, color="#d9534f", ls="--", head_width=0.03, length_includes_head=True)
                ax.text(x * 1.08, y * 1.08, nom, fontsize=8, color="#d9534f", style="italic")
        ax.axhline(0, color="k", lw=0.5); ax.axvline(0, color="k", lw=0.5)
        ax.set_xlim(-1.25, 1.25); ax.set_ylim(-1.25, 1.25); ax.set_aspect("equal")
        p = 100 * self.vp / self.vp.sum()
        ax.set_xlabel(f"{fa} ({p[a-1]:.1f} %)"); ax.set_ylabel(f"{fb} ({p[b-1]:.1f} %)")
        ax.set_title(titre or f"Cercle des corrélations {a}-{b}")
        return ax

    def fiche(self, nom, k=3):
        """Coordonnées, contributions et cos² d'un individu sur les k premiers axes."""
        cols = self.ind.columns[:k]
        return pd.DataFrame({"Coordonnée": self.ind.loc[nom, cols],
                             "Contribution (%)": self.ctr_ind.loc[nom, cols],
                             "cos²": self.cos2_ind.loc[nom, cols]}).T

    def proches(self, nom, k=2, n=4):
        """Individus les plus proches dans le sous-espace des k premiers axes."""
        F = self.ind.iloc[:, :k]
        return np.sqrt(((F - F.loc[nom]) ** 2).sum(axis=1)).drop(nom).sort_values().head(n).rename("Distance")

    def residus(self, nom, k=2):
        """Résidus d'un individu sur les k premiers axes."""
        F = self.ind.iloc[:, :k]
        return F.loc[nom] - F.loc[nom].dot(F.T) / F.shape[0]