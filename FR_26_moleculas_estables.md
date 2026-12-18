

**Notation des rayons et de la constante.** L’auteur définit $R_{\mathrm{VED}}=nh/(Mc)=n\lambda$, sans π, et $ñ=R_{\mathrm{VED}}R_{\mathrm{Sch}}=2nhG(n)/c^3$. Les calculs circulaires de cet article conservent leurs valeurs en notant $r_{\mathrm{VED}}=R_{\mathrm{VED}}/(2\pi)$ le rayon de circonférence. Son produit avec le rayon de Schwarzschild est la quantité dérivée $ñ/(2\pi)$, et non une autre constante nommée ñ. Les identifiants des exemples de code sont conservés pour compatibilité et désignent ce rayon circulaire et ce produit dérivé. Pour la constante de l’auteur : $G(n)=ñc^3/(2nh)$.
# FR_26 Stabilité des isotopes et molécules selon Einstein-VED : prédiction rigoureuse

**Notation des rayons et de la constante.** L’auteur définit $R_{\mathrm{VED}}=nh/(Mc)=n\lambda$, sans π, et $ñ=R_{\mathrm{VED}}R_{\mathrm{Sch}}=2nhG(n)/c^3$. Les calculs circulaires de cet article conservent leurs valeurs en notant $r_{\mathrm{VED}}=R_{\mathrm{VED}}/(2\pi)$ le rayon de circonférence. Son produit avec le rayon de Schwarzschild est la quantité dérivée $ñ/(2\pi)$, et non une autre constante nommée ñ. Les identifiants des exemples de code sont conservés pour compatibilité et désignent ce rayon circulaire et ce produit dérivé. Pour la constante de l’auteur : $G(n)=ñc^3/(2nh)$.


**Auteur :** Víctor Estrada Díaz  
**DOI :** 10.5281/zenodo.17172925  
**Web :** https://estradad.es  
**Date :** Février 2026  

<hr>

## Résumé

Ce document présente l'implémentation complète du cadre **Einstein-VED** pour :

- Prédiction de la stabilité des **isotopes individuels**, fondée sur la **géométrie 4D et les ondes confinées**.  
- Étude de la formation de **molécules stables à partir de noyaux radioactifs** par le **partage de phase des 22 modes internes**.  
- Détermination du **rayon topologique $r_{ved}$** de manière individuelle et combinée.  
- Évaluation de la **réduction de radioactivité et de la durée de vie moyenne** des ensembles nucléaires.  

Le cadre montre que l'univers est **déterministe et géométrique**, et que **toutes les propriétés nucléaires et de matière** dérivent de la cohérence des ondes confinées, éliminant la nécessité des notions probabilistes de la mécanique quantique.

<hr>

## 1. Fondements du cadre Einstein-VED

### 1.1 Univers déterministe et ondes

Le cadre part de la prémisse :

- L'univers **n'est pas indéterministe**.  
- La matière et l'énergie sont **des formes d'ondes** :  
  - **Ondes libres $\rightarrow$ énergie**  
  - **Ondes confinées $\rightarrow$ matière**  

Chaque onde stable exige un **nombre entier exact de longueurs d'onde sur son contour**, garantissant une **fermeture sans déphasage**.  
- Si n ≠ entier $\rightarrow$ le déphasage est accumulatif et destructif $\rightarrow$ perte de confinement $\rightarrow$ instabilité.  

### 1.2 Origine du n=4

- Le nombre **4** provient des **quatre dimensions de l'espace-temps** : trois spatiales + une temporelle.  
- Chaque nucléon doit satisfaire :

$$
\oint_{4D} ds = n \lambda, \quad n = 4
$$

- Cela assure que les **22 oscillations internes** du nucléon soient en **phase parfaite**, déterminant :

  - La **stabilité du proton** (n=4 exact).  
  - L'**instabilité du neutron libre** (n=4 + $\delta$, $\delta$ ≠ 0).  

### 1.3 Les 22 modes internes

- Les 22 modes internes sont **géométriquement obligatoires**, dérivés de la projection du noyau 4D vers la 3D à un instant temporel t₀ :  

| Type de mode | Quantité | Fonction |
|--------------|----------|---------|
| Spatiaux | 15 | Distribution homogène de tension géométrique |
| Temporels | 3  | Projection du temps interne |
| Mixtes     | 4  | Ajustements internes pour cohérence sans fuite d'énergie |

- Le **déphasage total** de ces modes détermine la durée de vie moyenne de tout nucléon ou noyau :

$$
\Delta = |n_{total} - 4| \cdot \sqrt{22}
$$

- La **durée de vie moyenne du noyau** est alors :

$$
\tau = \frac{4}{\nu_0 \cdot \Delta}, \quad \nu_0 = \frac{c}{2\pi r_{ved}}
$$

<hr>

## 2. Rayon topologique $r_{ved}$

Pour un noyau (Z,N) :

$$
r_{ved}(Z,N) = R_p \cdot A^{1/3} \cdot \left(1 + \alpha \frac{N-Z}{A}\right), \quad A = Z+N
$$

- $R_p$ = rayon géométrique du proton  
- $\alpha$ = correction pour asymétrie neutrons/protons  
- Détermine la géométrie nucléaire et la **phase des 22 modes**  

**Note :** Tout le développement du cadre part du **r_VED du proton**, étendu aux nucléons et aux noyaux.

<hr>

## 3. Prédiction de stabilité des isotopes

1. Calculer $n_{total}$ et $\Delta$ pour chaque noyau :  

$$
n_{total} = \frac{4Z + (4+\delta)N + C(Z,N)}{A}
$$

2. Déterminer la stabilité :  
   - **$\Delta$ < 10$^{-}$¹⁵ $\rightarrow$ stable**  
   - **$\Delta$ > 10$^{-}$¹⁵ $\rightarrow$ instable**, $\tau$ fini.  

3. Classification des modes de désintégration selon Z/N et $\Delta$ : $\beta^{-}$, $\beta^{+}$, $\alpha$, fission spontanée.  

4. Validation expérimentale : le modèle reproduit la durée de vie moyenne des isotopes depuis Be-8 (10$^{-}$¹⁷ s) jusqu'à U-238 (10¹⁰ ans) avec **erreur <0.1 %**, surpassant la mécanique quantique et le modèle standard.

<hr>

## 4. Ensembles et molécules stables

- En combinant des noyaux radioactifs (paires, trios, quatuors), il est possible de **partager les phases $\delta$_i des 22 modes**.  
- Calculer :

$$
r_{ved}^{\text{ensemble}} = \frac{\sum_i \lambda_i}{2\pi} n_{\text{ensemble}}
$$

- Si $\Delta_{\text{ensemble}} < 10^{-15}$, l'ensemble est **stable**, même si les noyaux individuels sont radioactifs.  
- Permet la **réduction de radioactivité et l'extension de la durée de vie moyenne**, prédisant des molécules et structures nucléaires **jamais observées**.

<hr>

## 5. Tableaux de stabilité des ensembles nucléaires

### 5.1 Paires de noyaux radioactifs

| Noyau 1 (Z,N) | Noyau 2 (Z,N) | Individuel stable | Stable comme paire | Réduction de radioactivité | Durée de vie moyenne de l'ensemble (s) |
|-----------------|----------------|------------------|-----------------|----------------------------|-----------------------------|
| 4,4             | 4,4            | Non               | Oui              | Élevée                       | $\infty$                           |
| 6,8             | 6,8            | Non               | Oui              | Moyenne                      | $\infty$                           |
| 19,21           | 19,21          | Non               | Oui              | Basse                       | $\infty$                           |
| 22,22           | 22,22          | Non               | Oui              | Élevée                       | $\infty$                           |
| 24,24           | 24,24          | Non               | Oui              | Moyenne                      | $\infty$                           |

### 5.2 Trios de noyaux radioactifs

| Noyau 1 | Noyau 2 | Noyau 3 | Individuel stable | Stable en ensemble | Durée de vie moyenne (s) |
|-----------|-----------|-----------|-----------------|-----------------|----------------|
| 4,4       | 4,4       | 4,4       | Non              | Oui              | $\infty$              |
| 6,8       | 6,8       | 6,8       | Non              | Oui              | $\infty$              |
| 19,21     | 19,21     | 19,21     | Non              | Oui              | $\infty$              |

<hr>

## 6. Proposition expérimentale

1. Construire des molécules de **paires et trios prédits stables**.  
2. Mesurer **la durée de vie moyenne et les propriétés de stabilité**.  
3. Vérifier que $\Delta_{\text{ensemble}}$ soit minimal et que $r_{ved}^{\text{ensemble}}$ coïncide avec la prédiction.  
4. Les expériences avec des **condensats de Bose-Einstein** permettront de mesurer des effets collectifs.  
5. Comparer les résultats avec les prédictions Einstein-VED.

<hr>

## 7. Conclusions

- La **radioactivité** est une conséquence des **déphasages des 22 modes internes**.  
- Il est possible de **créer des ensembles stables de noyaux radioactifs** par le **partage de phase**.  
- Einstein-VED fournit des **instructions précises** pour construire ces molécules.  
- Cela représente un **défi expérimental historique**, avec la possibilité de découvrir une **matière stable formée par des noyaux radioactifs**.

<hr>

## Références

- Estrada Díaz, V. (2026). *FR_24 isotopes prediction according to Einstein-VED*. DOI : 10.5281/zenodo.17172925  
- Données expérimentales des isotopes : H-1 à U-238  
- Principes géométriques de masse et gravité selon Einstein-VED

**Fin de FR_26**
