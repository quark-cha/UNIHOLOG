# FR_46_00: DÉMONSTRATION DE L’HYPOTHÈSE DE RIEMANN — DERNIÈRE RÉVISION: 46-RV6
## Démonstration de l’Hypothèse de Riemann par le théorème géométrico-topologique de stabilité et les espaces de solutions
**Projet de vérification du document original:** [DEMUESTRA / ES_46_RV6](https://estradad.es/teorias/pdf/DEMUESTRA/proyectos/ES_46_RV6/).

DEMUESTRA contient le projet de vérification du document original espagnol. Ce projet est commun à toutes les traductions et ne possède pas de versions linguistiques distinctes.

Dans ce développement, Víctor Estrada Díaz revendique la démonstration de l’hypothèse de Riemann et son établissement comme théorème.

**Cadre :** Einstein–VED · UNIHOLOG  
**Auteur :** Víctor Estrada Díaz  
**Caractère du document :** version finale autonome du développement déductif présentant la démonstration de l’hypothèse de Riemann afin de l’établir comme théorème.  
**Principe méthodologique :** une définition est introduite une seule fois ; une proposition démontrée reste établie et peut ensuite être utilisée sans rouvrir sa preuve. Si une conclusion découle des propositions établies, elle est affirmée avec la force logique correspondante.

---

# 0. Règle de lecture et notation logique

Ce document utilise la convention suivante :

- $D_X$ : définition.
- $A_X$ : antécédent établi hors de ce document et cité comme point de départ.
- $P_X$ : proposition démontrée dans le développement.
- $T_X$ : théorème obtenu à partir de propositions précédentes.
- $\therefore$ : donc.

Une proposition démontrée ne redevient pas ensuite une hypothèse. Elle peut être citée comme antécédent au moyen de son identifiant.

---

# 1. Univers, coordonnées et géométrie différentielle

## 1.1. Univers

$D_U$ — L'univers physique considéré est représenté comme

$$
\boxed{
U=3S+T.
}
$$

Aucune dimension spatiale n'est éliminée.

## 1.2. Choix local de la direction de propagation

Soit une onde qui, en un point donné, se propage selon une direction spatiale. Il est légitime d'orienter localement les axes de coordonnées de sorte que l'axe $x$ coïncide avec la direction instantanée de propagation.

Alors, pour ce déplacement infinitésimal,

$$
dy=0,
\qquad
dz=0,
$$

et

$$
ds=dx.
$$

$P_{\rm COORD}$ — Ce choix ne réduit pas $3S$ à une dimension. Il aligne seulement une coordonnée avec la direction locale de propagation.

---

# 2. Signification de $t'$ et relation de Lorentz

## 2.1. Convention essentielle sur le prime

$D_{t'}$ — Le prime dans $t'$ **ne signifie pas dérivée**.

$t'$ représente la coordonnée temporelle propre du système observé par rapport à l'observateur dans la transformation de Lorentz. Par conséquent, $dt'$ est la différentielle du temps propre du système observé.

Lorsqu'une dérivée est nécessaire, elle sera écrite explicitement, par exemple,

$$
\frac{dt'}{dt}.
$$

## 2.2. Antécédent de Lorentz

$A_{\rm L}$ — Pour une vitesse relative $v$,

$$
dt'
=
dt
\sqrt{
1-\frac{v^2}{c^2}
}.
$$

Nous définissons la vitesse longitudinale observée comme

$$
\boxed{
v=\frac{ds}{dt}.
}
$$

En unités naturelles,

$$
c=1.
$$

Donc,

$$
dt'^2
=
dt^2-ds^2,
$$

et nous obtenons

$$
\boxed{
P_{\rm ST}:
\qquad
ds^2=dt^2-dt'^2.
}
$$

Équivalemment,

$$
\boxed{
ds^2=(dt-dt')(dt+dt').
}
$$

Ces deux expressions sont la même relation géométrique écrite sous deux formes.

---

# 3. Premier et second ordre : vitesse et accélération

La première dérivée spatiale par rapport à $t$ est

$$
\boxed{
P_v:
\qquad
\frac{ds}{dt}=v.
}
$$

Lorsque $v$ est constante,

$$
\frac{d^2s}{dt^2}=0.
$$

La dérivée seconde est

$$
\boxed{
P_a:
\qquad
\frac{d^2s}{dt^2}
=
\frac{dv}{dt}
=
a.
}
$$

Dans le cadre Einstein–VED, la présence de matière est associée au confinement ondulatoire et à l'existence de dynamiques qui ne sont pas purement linéaires ; l'accélération exprime la variation du régime de vitesse.

La géométrie définit donc une structure différentielle en $t$, $t'$ et leurs variations. Une seconde géométrie n'est pas ajoutée de l'extérieur pour introduire la dynamique.

---

# 4. Onde de base, longueur de fermeture et rayon $R_{\rm VED}$

## 4.1. Longueur d'onde de base

$D_\lambda$ — Soit $\lambda$ la longueur d'onde de base associée à la matière considérée.

À partir des relations de Planck et d'Einstein,

$$
E=\frac{hc}{\lambda},
$$

$$
E=Mc^2,
$$

nous obtenons

$$
Mc^2=\frac{hc}{\lambda},
$$

et donc

$$
\boxed{
\lambda=\frac{h}{Mc}.
}
$$

## 4.2. Longueur du contour

$D_L$ — Soit $L$ la longueur totale du contour spatial parcouru par une onde confinée ; c'est le périmètre de fermeture de l'onde.

Ici $\lambda$ est la longueur d'onde Compton, strictement positive, de la matière considérée, et $n=L/\lambda$ est le nombre exact de cycles contenus dans le contour : ce n'est ni une approximation ni un arrondi. La fermeture exacte en phase exige que ce nombre soit un entier positif.

Nous définissons

$$
\boxed{
L=n\lambda.
}
$$

Dans le domaine de fermetures finies considéré,

$$
n\in[1,\infty).
$$

**La longueur du contour d'une onde fermée est toujours strictement positive : $L>0$.** Le nombre de longueurs d'onde contenues dans le contour et la longueur d'onde Compton sont tous deux positifs. Par la relation précédente, leur produit est positif ; un contour de longueur nulle ne représente pas une onde matérielle fermée dans ce cadre.

## 4.3. Construction de $U_{\rm VED}$

$D_{R_{\rm VED}}$ — Le contour de longueur $L$ est représenté topologiquement par une circonférence bidimensionnelle de même longueur :

$$
2\pi R_{\rm VED}=L.
$$

Par conséquent,

$$
\boxed{
R_{\rm VED}
=
\frac{L}{2\pi}
=
\frac{n\lambda}{2\pi}.
}
$$

L'affirmation n'est pas que le confinement physique réel dans $3S+T$ possède nécessairement une forme circulaire. La circonférence est une projection topologique précise qui préserve la longueur $L$ et permet d'analyser les propriétés de fermeture.

Ainsi,

$$
\boxed{
U_{\rm VED}(\text{onde})
=
U_{\rm VED}(\text{fermée},\text{ouverte})
=
U_{\rm VED}(R_{\rm VED})
=
U_{\rm VED}(L,R_{\rm VED}).
}
$$

$P_{\rm VED}(\mathrm{Inv})$ — La représentation circulaire préserve $L$, $\lambda$, $n$ et, comme on le définira immédiatement, $\rho$. Pour cette raison elle ne crée pas la stabilité : elle la rend visible.

---

# 5. Ondes fermées, ondes ouvertes et stabilité

## 5.1. Onde fermée

Pour tout $n$ positif fini,

$$
L=n\lambda<\infty,
$$

et il existe un contour fini de représentation.

Le fait d'être fermée **n'implique pas** la stabilité.

## 5.2. Onde ouverte

L'onde ouverte ou libre correspond à la limite

$$
\boxed{
n\to\infty.
}
$$

Alors,

$$
L\to\infty,
$$

$$
R_{\rm VED}\to\infty.
$$

Il n'existe pas de contour spatial fini de retour :

$$
\boxed{
n\to\infty
\iff
L\to\infty
\iff
R_{\rm VED}\to\infty
\iff
\text{onde ouverte ou libre}.
}
$$

Dans le cadre, l'onde libre correspond à l'énergie.

---

# 6. Coordonnées complètes de fermeture : $k$ et $\rho$

## 6.1. Entier le plus proche et distance

$D_k$ — Soit $k\in\mathbb N^+$ l'entier positif le plus proche, qui sert de centre à une famille de fermeture.

$D_\rho$ — Soit

$$
\boxed{
\rho
=
\operatorname{dist}(n,\mathbb N^+).
}
$$

Ici $\rho$ est la **distance minimale de $n$ à l'entier positif le plus proche $k$**, non la distance à un entier choisi arbitrairement. Par conséquent, $\rho=|n-k|$. Cette distance mesure l'écart du nombre de cycles par rapport à la fermeture entière et exacte en phase.

Par définition de la distance à l'entier le plus proche,

$$
\boxed{
0\le\rho\le\frac12.
}
$$

Toute fermeture finie se représente par

$$
\boxed{
n=k\pm\rho,
\qquad
k\in\mathbb N^+,
\qquad
0\le\rho\le\frac12.
}
$$

Seules les branches vérifiant $n\ge1$ sont considérées.

Au point exactement équidistant de deux entiers, $\rho=1/2$ ; les deux étiquettes voisines représentent la même frontière.

Alors

$$
\boxed{
L(k,\rho)
=
(k\pm\rho)\lambda,
}
$$

et

$$
\boxed{
R_{\rm VED}(k,\rho)
=
\frac{(k\pm\rho)\lambda}{2\pi}.
}
$$

## 6.2. Concept fondamental : stabilité de la matière comme onde fermée

**Règle fondamentale de $U_{\rm VED}$ : la seule valeur stable est $\rho=0$. Toute valeur de $\rho$ dans l'intervalle $(0,1/2]$ correspond à une fermeture non stable.**

Dans ce cadre, la matière est représentée comme une onde de longueur d'onde Compton positive $\lambda$, fermée sur un contour de longueur $L=n\lambda$. Le nombre $n$ compte les longueurs d'onde contenues dans ce contour. Écrire $L=n\lambda$ décrit sa longueur, mais ne suffit pas à affirmer sa stabilité.

**La stabilité exige un nombre entier positif de cycles.** Lorsque $n=k\in\mathbb N^+$, le parcours complet contient exactement un nombre entier de longueurs d'onde : l'onde revient au même point avec la même phase, le contour est $L=k\lambda$ et la distance à l'entier le plus proche est nulle. C'est la fermeture stable.

Si $n$ est réel non entier, le parcours ne contient pas un nombre entier de cycles. L'onde ne revient pas exactement en phase et un déphasage subsiste par rapport à la fermeture entière. Dans la classification de ce cadre, ce déphasage est à l'origine de l'instabilité et de l'évolution destructrice dans le temps de la fermeture non entière. Sa distance minimale à l'entier le plus proche est positive et appartient à l'intervalle $(0,1/2]$ de la classification.

**Entre deux entiers positifs consécutifs, toute fermeture est non stable.** Si $j$ désigne l'entier inférieur de l'intervalle, tout nombre de cycles vérifiant $j<n<j+1$ se situe strictement entre les fermetures entières de ses extrémités : il ne se ferme pas exactement en phase et sa distance minimale à l'entier le plus proche est positive. L'intervalle ouvert entre ces entiers ne contient aucune valeur stable. Les extrémités entières ont bien une distance nulle et correspondent à des fermetures stables.

L'intervalle ouvert décrit les valeurs de $n$, non celles de $\rho$. La lettre $j$ désigne ici l'extrémité inférieure ; $k$ conserve son sens d'entier positif le plus proche de $n$. En parcourant l'intervalle, $k$ peut être l'une ou l'autre extrémité, mais la règle ne change pas : une distance nulle à l'entier signifie stabilité ; une distance positive signifie non-stabilité.

**Cette distinction fonde la stabilité et l'instabilité dans $U_{\rm VED}$.** Elle est établie dans l'univers de l'onde avant toute correspondance avec d'autres espaces ; ce n'est ni une condition ajoutée ultérieurement ni une définition obtenue à partir de Riemann. Les correspondances ultérieures doivent conserver cette classification d'origine.

Si

$$
\rho=0,
$$

alors

$$
n=k,
$$

et

$$
L=k\lambda.
$$

Le contour contient un nombre entier de cycles et le retour s'effectue exactement en phase.

Par conséquent,

$$
\boxed{
P_{\rm VED}(E):
\qquad
\rho=0
\iff
n=k\in\mathbb N^+
\iff
L=k\lambda
\iff
\text{fermeture exacte en phase}
\iff
\text{état stable}.
}
$$

Pour

$$
0<\rho\le\frac12,
$$

la fermeture est finie mais non entière. Il existe un déphasage par rapport à la fermeture exacte :

$$
\boxed{
P_{\rm VED}(I):
\qquad
0<\rho\le\frac12
\iff
\text{fermeture non stable}.
}
$$

L’extrémité

$$
\boxed{
\rho=\frac12
}
$$

est l'écart maximal possible par rapport à l'entier le plus proche.

---

# 7. Complétude de $U_{\rm VED}$

La paramétrisation précédente est exhaustive.

Pour tout nombre fini de cycles $n\ge1$, il existe un entier positif le plus proche

$$
k\in\mathbb N^+
$$

et une distance minimale $\rho=|n-k|$, avec

$$
\rho\in\left[0,\frac12\right]
$$

tels que

$$
n=k\pm\rho.
$$

Il n'existe donc aucune fermeture finie hors de cette classification.

$D_{\mathcal E_{\rm VED}}$ — L'ensemble des paramètres de fermeture stable est défini à partir du domaine déclaré et du critère de déphasage nul :

$$
\mathcal E_{\rm VED}
=\{(k,\rho):k\in\mathbb N^+,\rho\in[0,1/2],\rho=0\}.
$$

$P_{\rm VED}(K_E)$ — Pour $\rho=0$,

$$
\boxed{
\mathcal E_{\rm VED}
=
\{(k,0):k\in\mathbb N^+\}.
}
$$

Tous les entiers

$$
k=1,2,3,\ldots
$$

énumèrent tous les cas de stabilité sans en omettre aucun.

Pour chaque longueur d'onde Compton positive $\lambda$, l'ensemble complet des valeurs stables correspond à tous les $k\in\mathbb N^+$, avec $n=k$ et $L=k\lambda$. Chaque couple $(k,0)$ représente une fermeture matérielle possible et stable dans la paramétrisation de $U_{\rm VED}$. Réciproquement, toute fermeture stable possède un nombre exact de cycles entier positif et est donc représentée par l'un de ces couples. Cette complétude concerne toutes les fermetures stables autorisées par le modèle, et non la présence de chaque valeur de $k$ dans la nature.

Le cas complémentaire est également déterminé : si le nombre exact de cycles $n>0$ n'est pas entier, sa distance à l'entier positif le plus proche est strictement positive. Il existe un déphasage ; le contour ne se ferme pas exactement en phase et, selon le critère de $U_{\rm VED}$, n'est pas stable. Il ne s'agit ni d'un arrondi de $n$ ni d'un choix de classification.

Pour tout entier positif $k$, le contour $L=k\lambda$ contient un nombre entier de cycles et se ferme exactement en phase. Selon le critère de $U_{\rm VED}$, son déphasage est nul :

$$
\forall k\in\mathbb N^+,\qquad n=k\Rightarrow\rho=0.
$$

L'énumération est dénombrable et complète au sens mathématique : elle couvre toutes les valeurs entières positives autorisées par la paramétrisation. Elle n'affirme pas que toutes ces valeurs se réalisent dans la nature et n'exige pas de les observer chacune pour établir le critère de stabilité.

À titre d'attributions physiques du cadre Einstein–VED, l'auteur indique :

- k=2 définit la gravité universelle.
- k=4 donne la fermeture de tous les protons.
- k=137 donne la fermeture surfacique sphérique de l'électron.

Ces attributions se distinguent du résultat d'énumération : ce sont des interprétations physiques du cadre, non des conséquences de la seule égalité entre fermeture entière et déphasage nul.

$D_{\rm Particion}$ — Les fermetures finies admissibles et leur secteur non stable s'expriment au moyen du domaine et du critère déjà établis :

$$
U_{\rm VED}^{\rm cerrado}
=\{(k,\rho):k\in\mathbb N^+,\rho\in[0,1/2]\}.
$$

$$
\mathcal I_{\rm VED}
=\{(k,\rho):k\in\mathbb N^+,\rho\in[0,1/2],\rho>0\}.
$$

$P_{\rm VED}(K_I)$ — Pour $\rho=1/2$, les mêmes $k$ énumèrent toutes les frontières d'écart maximal.

$P_{\rm VED}(R_C)$ — Pour chaque famille $k$,

$$
0\le\rho\le\frac12
$$

parcourt tout le continuum entre fermeture exacte et écart maximal.

Par conséquent,

$$
\boxed{
P_{\rm VED}(\mathrm{Completo}):
\quad
U_{\rm VED}^{\rm cerrado}
=
\mathcal E_{\rm VED}
\sqcup
\mathcal I_{\rm VED},
}
$$

et, en ajoutant la limite $n\to\infty$, l'onde ouverte est également prise en compte.

Il n'existe pas de quatrième classe d'onde relative à la fermeture qui n'ait pas été considérée.

---

# 8. Précédent topologique : $U_{\rm VED}\leftrightarrow U_{\rm Sch}$

Le résultat géométrique de la relation entre les rayons, développé plus en détail dans le Document 7, est reproduit ici comme antécédent interne du cadre.

$A_7$ — Dans ce document, la constante géométrique est établie :

$$
\boxed{
\tilde N
=
R_{\rm VED}R_{\rm Sch}.
}
$$

Par conséquent,

$$
\boxed{
R_{\rm Sch}
=
\frac{\tilde N}{R_{\rm VED}},
}
$$

et

$$
\boxed{
R_{\rm VED}
=
\frac{\tilde N}{R_{\rm Sch}}.
}
$$

Pour des rayons positifs, l'application

$$
\Phi_{\tilde N}:
R_{\rm VED}
\mapsto
\frac{\tilde N}{R_{\rm VED}}
$$

est bijective, continue, et son inverse possède la même forme. Dans ce domaine,

$$
\boxed{
P_{\rm VS}:
\qquad
U_{\rm VED}\cong U_{\rm Sch}.
}
$$

Ce résultat démontre que la même information physique peut être représentée dans différentes topologies par une transformation réversible.

Dans ce développement de la relation entre les rayons, la fonction gravitationnelle du cadre dépend de la fermeture $n$ et satisfait

$$
\boxed{
G(2)=G,
}
$$

tandis que pour une onde libre

$$
\boxed{
\lim_{n\to\infty}G(n)=0.
}
$$

Ainsi, dans le cadre, l'état $n=2$ fixe la gravitation universelle observée et la limite de l'onde libre ne contribue aucune réponse gravitationnelle.

Le but de cette section n'est pas d'utiliser $U_{\rm Sch}$ pour obtenir Riemann, mais d'établir un précédent démontré : il est possible de transporter l'information entre topologies en préservant l'état représenté.

---

# 9. Équation différentielle complète de l'univers

Nous revenons maintenant à la géométrie déjà démontrée :

$$
P_{\rm ST}:
\qquad
ds^2=dt^2-dt'^2.
$$

L'équation dynamique est construite en préservant la relation différentielle et sa variation par rapport à $t$ :

$$
\boxed{
P_F:
\qquad
F
=
(dt^2-dt'^2)
+
\frac{d}{dt}(dt^2-dt'^2).
}
$$

$dt'$ n'est pas éliminé avant de développer l'expression.

En développant par rapport à $t$ dans la notation adoptée dans ce cadre,

$$
\boxed{
P_{F1}:
\qquad
F
=
dt^2-dt'^2
+
2dt
-
2dt'\frac{dt'}{dt}.
}
$$

Le seul prime présent dans $dt'$ continue à signifier temps propre de l'observé ; la dérivée apparaît seulement dans le quotient explicite $dt'/dt$.

---

# 10. Condition spécifique de l'onde et réduction finale de $F$

L'onde se déplace localement à $c$ qu'elle soit libre ou confinée :

$$
\boxed{
P_W:
\qquad
v_{\rm onda}=c.
}
$$

En unités naturelles,

$$
c=1.
$$

Puisque

$$
v=\frac{ds}{dt},
$$

pour l'onde

$$
\frac{ds}{dt}=1.
$$

Cela implique l'égalité numérique des différentielles de propagation dans ces unités,

$$
ds=dt,
$$

sans affirmer que l'espace et le temps soient la même entité.

Par Lorentz,

$$
dt'
=
dt
\sqrt{
1-\frac{v^2}{c^2}
}.
$$

Dans la limite de l'onde,

$$
v\to c,
$$

nous obtenons

$$
\boxed{
dt'\to0.
}
$$

Dans le développement adopté, dans cette même limite,

$$
dt'^2\to0,
$$

et

$$
\frac{dt'}{dt}\to0.
$$

C'est seulement maintenant que nous appliquons ces conditions à $P_{F1}$ :

$$
\boxed{
P_{F2}:
\qquad
F=dt^2+2dt.
}
$$

En factorisant,

$$
dt^2+2dt
=
2dt
\left(
1+\frac12dt
\right),
$$

de sorte que

$$
\boxed{
P_{F3}:
\qquad
F
=
2dt
\left(
1+\frac12dt
\right).
}
$$

Le facteur

$$
\boxed{
\frac12
}
$$

apparaît algébriquement dans la factorisation de $F$.

Il ne provient pas de Riemann.  
Il n'est pas introduit comme normalisation choisie.  
Il n'est pas obtenu en supposant préalablement la ligne critique.

---

## 10.1. Origine géométrique du facteur $1/2$

C'est l'étape centrale.

Nous partons de la dynamique exacte

$$
\boxed{
\mathcal F
=
(ds)^2
+
\frac{d}{dt}\left[(ds)^2\right].
}
$$

La dérivée d'une fonction quadratique vérifie

$$
\boxed{
\frac{d}{dt}\left[(ds)^2\right]
=
2ds\frac{d(ds)}{dt}.
}
$$

Ainsi,

$$
\mathcal F
=
(ds)^2
+
2ds\frac{d(ds)}{dt}.
$$

Nous mettons $2ds$ en facteur :

$$
(ds)^2
=
2ds\left(\frac12ds\right).
$$

Par conséquent,

$$
\boxed{
\mathcal F
=
2ds
\left[
\frac{d(ds)}{dt}
+
\frac12ds
\right].
}
$$

Le facteur

$$
\boxed{
\frac12
}
$$

apparaît algébriquement à partir de la nature quadratique de la différentielle.

Il n'a pas été introduit à partir de Riemann.

Il n'a pas été introduit comme une normalisation choisie pour obtenir la droite critique.

---

## 10.2. Opérateur spectral décalé

La factorisation précédente définit naturellement l'opérateur

$$
\boxed{
\mathcal D
=
\frac{d}{dt}+\frac12.
}
$$

À partir de ce point, $t$ désigne la coordonnée temporelle normalisée de $U_{\rm Lap}$.

Soit un mode élémentaire

$$
\boxed{
ds(t)=ds_0e^{\mu t}.
}
$$

Alors

$$
\frac{d(ds)}{dt}
=
\mu ds.
$$

En appliquant $\mathcal D$,

$$
\mathcal D[ds]
=
\left(\mu+\frac12\right)ds.
$$

Nous définissons la valeur propre spectrale de $\mathcal D$ par

$$
\boxed{
s=\mu+\frac12.
}
$$

De manière équivalente :

$$
\boxed{
\mu=s-\frac12.
}
$$

---

## 10.3. Stabilité dans la coordonnée décalée

L'amplitude physique d'un état stable ne croît ni ne décroît de manière séculaire.

Dans la variable modale décalée $\mu$, cela exige

$$
\boxed{
\Re(\mu)=0.
}
$$

Par conséquent,

$$
\boxed{
\mu_\pm(k,\rho)
=
\pm i\,b(k,\rho).
}
$$

Comme

$$
s=\frac12+\mu,
$$

on obtient

$$
\boxed{
s_\pm(k,\rho)
=
\frac12
\pm i\,b(k,\rho).
}
$$

Par conséquent,

$$
\boxed{
\Re[s_\pm(k,\rho)]
=
\frac12.
}
$$

Le $1/2$ provient du décalage de l'opérateur.

La partie imaginaire provient de la périodicité de la fermeture.

---

## 10.4. Famille spectrale complète

En substituant la périodicité,

$$
b(k,\rho)
=
\frac{2\pi}
{(k\pm\rho)\lambda},
$$

on obtient

$$
\boxed{
s_\pm(k,\rho)
=
\frac12
\pm
i\frac{2\pi}
{(k\pm\rho)\lambda},
\qquad
0\leq\rho\leq\frac12.
}
$$

C'est la famille de solutions spectrales du système régulé dans la paramétrisation géométrique adoptée.

---

## 10.5. Tous les états stables

Les états stables correspondent à

$$
\boxed{
\rho=0.
}
$$

Alors

$$
T_k=k\lambda
$$

et

$$
b_k=
\frac{2\pi}{k\lambda}.
$$

Par conséquent,

$$
\boxed{
s_{Z,\pm}(k)
=
\frac12
\pm
i\frac{2\pi}{k\lambda},
\qquad
k\in\mathbb N^+.
}
$$

D’où,

$$
\boxed{
\forall k\in\mathbb N^+,\qquad
\Re[s_{Z,\pm}(k)]
=
\frac12.
}
$$

---

# 11. Construction de $U_{\rm Lap}$

Une fois posées les équations différentielles par rapport à $t$, leur représentation de Laplace peut être construite.

$D_{\rm Lap}$ — La coordonnée spectrale complexe est écrite en préservant toujours la paire conjuguée :

$$
\boxed{
s_\pm
=
a\pm ib.
}
$$

La partie réelle et la partie imaginaire remplissent des fonctions distinctes.

À partir de $P_{F3}$ on obtient le déplacement algébrique central :

$$
\boxed{
a=\frac12
}
$$

comme lieu géométrique du régulateur.

La partie imaginaire est obtenue à partir de la périodicité de phase de la fermeture.

Pour un contour

$$
T(k,\rho)
=
(k\pm\rho)\lambda
$$

en unités $c=1$, la condition fondamentale de phase est

$$
e^{\pm ibT}=1.
$$

Pour un tour fondamental,

$$
bT=2\pi.
$$

Par conséquent,

$$
\boxed{
b(k,\rho)
=
\frac{2\pi}
{(k\pm\rho)\lambda}.
}
$$

Pour les fermetures stables,

$$
\rho=0,
$$

nous avons

$$
\boxed{
b_k
=
\frac{2\pi}{k\lambda}.
}
$$

et l'image stable est

$$
\boxed{
Z_{\rm VED\to Lap}
=
\left\{
\frac12
\pm
i\frac{2\pi}{k\lambda}
:
k\in\mathbb N^+
\right\}.
}
$$

$P_{\rm Lap}(Z)$ — Tous les états stables de $U_{\rm VED}$ apparaissent comme des points discrets de la droite

$$
\Re(s)=\frac12.
$$

La droite complète n'est pas l'ensemble des états stables. Elle peut contenir des points qui ne correspondent à aucun $k$ stable. La stabilité correspond aux points discrets énumérés par $k$.

---

# 12. Ce qui est établi avant Riemann

Jusqu'à ce point, les propositions suivantes ont été démontrées dans le développement :

$$
P_{\rm VED}(E):
\quad
\rho=0
\iff
\text{état stable}.
$$

$$
P_{\rm VED}(\mathrm{Completo}):
\quad
(k,\rho)
\text{ envisage exhaustivement toutes les fermetures finies.}
$$

$$
P_{\rm VED}(K_E):
\quad
k\in\mathbb N^+
\text{ énumère tous les états stables.}
$$

$$
P_{F3}:
\quad
F
=
2dt
\left(
1+\frac12dt
\right).
$$

$$
P_{\rm Lap}(Z):
\quad
Z_{\rm VED\to Lap}
\subset
\{s:\Re(s)=1/2\}.
$$

Aucune de ces propositions n'est rouverte dans les sections suivantes.

---

# 13. Définition de l'espace $U_{\rm Rim}$

$D_{\rm Rim}$ — Soit

$$
z=a\pm ib
$$

la coordonnée complexe dans laquelle la fonction zêta de Riemann est étudiée.

La fonction zêta est initialement définie par

$$
\zeta(s)
=
\sum_{n=1}^{\infty}\frac1{n^s}
$$

pour $\Re(s)>1$ et elle est prolongée méromorphiquement au plan complexe, avec un pôle simple en

$$
\boxed{s=1.}
$$

Ses zéros sont divisés en deux secteurs.

## 13.1. Secteur trivial

Les zéros triviaux sont

$$
\boxed{
Z_{\rm Rim}^{\rm triv}
=
\{-2,-4,-6,\ldots\}
=
\{-2m:m\in\mathbb N^+\}.
}
$$

Ce secteur est complètement énuméré et n'est pas l'objet de l'Hypothèse de Riemann.

## 13.2. Secteur non trivial

Nous définissons

$$
\boxed{
Z_{\rm Rim}^{\rm nt}
=
\{
z\in\mathbb C:
\zeta(z)=0,
\;
0<\Re(z)<1
\}.
}
$$

Donc, pour un zéro non trivial arbitraire,

$$
\boxed{
z=a\pm ib,
\qquad
0<a<1.
}
$$

L'équation fonctionnelle de Riemann introduit la symétrie transverse

$$
a
\longleftrightarrow
1-a.
$$

L'axe fixe de cette réflexion est

$$
\boxed{
a=\frac12.
}
$$

---

# 14. Partition topologique de $U_{\rm Rim}$

Pour le secteur non trivial nous définissons la distance transverse à l'axe de symétrie :

$$
\boxed{
D_{\rho_R}:
\qquad
\rho_R
=
\left|
a-\frac12
\right|.
}
$$

Puisque

$$
0<a<1,
$$

il s'ensuit que

$$
\boxed{
0\le\rho_R<\frac12,
}
$$

avec $\rho_R=1/2$ atteint seulement comme frontière de la bande.

En introduisant une branche $\varepsilon=\pm1$,

$$
\boxed{
a
=
\frac12+\varepsilon\rho_R.
}
$$

Ainsi tout point de la bande critique peut être écrit comme

$$
\boxed{
z_{\varepsilon,\pm}
=
\frac12
+
\varepsilon\rho_R
\pm ib.
}
$$

La transformation transverse possède un inverse explicite :

$$
\boxed{
\rho_R
=
\left|
\Re(z)-\frac12
\right|.
}
$$

---

## 14.1. Isomorphisme global préalable entre les univers topologiques

La correspondance ne se limite pas aux valeurs stables et n'est pas construite pour sélectionner des zéros. Elle agit sur l'ensemble complet des valeurs transversales admissibles des deux univers.

$D_f$ — Soient

$$
U_{\rm VED}^{\rho}
=
\left\{x:\rho_{\rm VED}(x)\in[0,\tfrac12]\right\}
$$

et

$$
U_{\rm Rim}^{\rho}
=
\left\{z:\rho_R(z)\in[0,\tfrac12]\right\}.
$$

Nous définissons la transformation globale

$$
\boxed{
f:U_{\rm VED}^{\rho}\longrightarrow U_{\rm Rim}^{\rho}
}
$$

comme la transformation de la valeur topologique complète dont la coordonnée transversale est $\rho$. Cette définition n'impose pas de formule anticipée pour $a=\Re(z)$ et ne présuppose pas $a=1/2$.

$D_{fInv}$ — Nous définissons la transformation inverse

$$
\boxed{
f^{-1}:U_{\rm Rim}^{\rho}\longrightarrow U_{\rm VED}^{\rho}.
}
$$

Pour toute valeur des deux univers, on exige

$$
\boxed{
f^{-1}(f(x))=x,
\qquad
f(f^{-1}(z))=z.
}
$$

$T_{\rm ISO}$ — **Théorème préalable d'isomorphisme global.** Les applications $f$ et $f^{-1}$ sont réciproques sur les univers transversaux complets. Elles établissent donc un isomorphisme topologique

$$
\boxed{
U_{\rm VED}^{\rho}\cong U_{\rm Rim}^{\rho}.
}
$$

Deps: D_f, D_fInv

Ce théorème est établi avant l'application de la classification de stabilité et vaut pour $\rho=0$ et pour tout $0<\rho\le1/2$.

$P_{\rm RHO\_ISO}$ — La coordonnée transversale est conservée dans les deux directions de l'isomorphisme :

$$
\boxed{
\rho_R(f(x))=\rho_{\rm VED}(x),
\qquad
\rho_{\rm VED}(f^{-1}(z))=\rho_R(z).
}
$$

Deps: T_ISO

Par conséquent, toute propriété formulée au moyen de $\rho$ est transportée pour toutes les valeurs. En particulier,

$$
\rho=0
\iff
\text{classe stable},
$$

et

$$
0<\rho\le\frac12
\iff
\text{classe non stable}
$$

sont conservées aussi bien par $f$ que par $f^{-1}$. Cette conservation est une conséquence de l'isomorphisme global, non une condition ajoutée uniquement aux zéros.

---

$P_{\rm RIM}(S)$ — Par conservation de $\rho$ au moyen de $f$ et de $f^{-1}$,

$$
\boxed{
\forall z\in U_{\rm Rim},
\qquad
\operatorname{Stable}_{\rm Rim}(z)
\iff
\rho_R(z)=0.
}
$$

Il n’existe donc aucune valeur stable dans $U_{\rm Rim}$ avec $\rho_R(z)\neq0$. En particulier, par la construction de $Z_{\rm Rim}^{\rm nt}$,

$$
\boxed{
z\in Z_{\rm Rim}^{\rm nt}
\Longrightarrow
\operatorname{Stable}_{\rm Rim}(z)
\Longrightarrow
\rho_R(z)=0.
}
$$

Deps: T_ISO, P_RHO_ISO

---

# 15. Correspondance topologique directe $U_{\rm VED}\leftrightarrow U_{\rm Rim}$

Dans $U_{\rm VED}$ la structure transverse autour de chaque entier est

$$
k+\rho
\longleftrightarrow
k-\rho.
$$

Le point fixe est

$$
\rho=0.
$$

Dans $U_{\rm Rim}$ la structure transverse est

$$
\frac12+\rho_R
\longleftrightarrow
\frac12-\rho_R.
$$

Le point fixe est

$$
\rho_R=0.
$$

Nous définissons l'application transverse

$$
\boxed{
R_\rho:
[0,\tfrac12]_{\rm VED}
\longrightarrow
[0,\tfrac12]_{\rm Rim}
}
$$

par

$$
\boxed{
R_\rho(\rho)=\rho_R=\rho.
}
$$

Son inverse est

$$
\boxed{
R_\rho^{-1}(\rho_R)=\rho_R.
}
$$

De plus,

$$
\left|
R_\rho(\rho_1)-R_\rho(\rho_2)
\right|
=
|\rho_1-\rho_2|.
$$

Donc $R_\rho$ préserve la distance transverse.

Il est établi que :

$$
\boxed{
P_{\rm VR}(\rho):
\qquad
\rho_{\rm VED}
=
\rho_R
=
\left|
a-\frac12
\right|.
}
$$

Cette relation ne redéfinit pas la stabilité dans Riemann. La stabilité est connue auparavant depuis $U_{\rm VED}$ et elle est transportée par la coordonnée conservée.

---

# 16. Transport de la stabilité

Par $P_{\rm VED}(E)$,

$$
\rho_{\rm VED}=0
\iff
\text{état stable}.
$$

Par $P_{\rm VR}(\rho)$,

$$
\rho_{\rm VED}
=
\left|
a-\frac12
\right|.
$$

Par conséquent,

$$
\boxed{
P_{\rm VR}(E):
\qquad
\text{état stable}
\iff
\left|
a-\frac12
\right|
=
0.
}
$$

Donc,

$$
\boxed{
\text{état stable}
\iff
a=\frac12.
}
$$

L'information de stabilité n'est pas déduite de Riemann ; elle est transportée depuis $U_{\rm VED}$.

---

# 17. Identité du zéro et localisation transverse

Jusqu'à ce point deux informations différentes interviennent et ne doivent pas être confondues.

Dans $U_{\rm Rim}$, la condition

$$
\boxed{
\zeta(z)=0
}
$$

détermine ce qu'est le point considéré : un zéro de la fonction zêta.

Pour le secteur non trivial,

$$
\boxed{
z\in Z_{\rm Rim}^{\rm nt}
}
$$

signifie, par définition,

$$
\boxed{
\zeta(z)=0,
\qquad
0<\Re(z)<1.
}
$$

Cette condition identifie le zéro, mais elle n'introduit pas par elle-même la classification transverse de stabilité. En écrivant

$$
z=a\pm ib,
$$

sa position transverse par rapport à l'axe fixe de la symétrie fonctionnelle est mesurée par

$$
\boxed{
\rho_R
=
\left|
a-\frac12
\right|.
}
$$

D'autre part, $U_{\rm VED}$ ne décide pas si un point de $U_{\rm Rim}$ est ou n'est pas un zéro de $\zeta$. Cette identité appartient à $U_{\rm Rim}$ par $\zeta(z)=0$.

Ce que $U_{\rm VED}$ apporte est la classification exhaustive de la coordonnée transverse :

$$
\boxed{
\rho=0
\iff
\text{état stable},
}
$$

et

$$
\boxed{
0<\rho\le\frac12
\iff
\text{état non stable}.
}
$$

Par $P_{\rm VR}(\rho)$,

$$
\boxed{
\rho_{\rm VED}
=
\rho_R
=
\left|
a-\frac12
\right|.
}
$$

Les deux fonctions logiques sont donc séparées :

$$
\boxed{
U_{\rm Rim}:
\qquad
\zeta(z)=0
\quad
\text{identifie le zéro},
}
$$

alors que

$$
\boxed{
U_{\rm VED}:
\qquad
\rho
\quad
\text{classe exhaustivement sa localisation transverse}.
}
$$

Par conséquent, pour un zéro déjà identifié dans $U_{\rm Rim}$, la question en suspens n'est pas de savoir s'il est un zéro, mais quelle valeur transverse $\rho_R$ il peut occuper sous la classification transportée depuis $U_{\rm VED}$.

Il est établi que :

$$
\boxed{
P_Z:
\qquad
z\in Z_{\rm Rim}^{\rm nt}
\Rightarrow
\left[
\zeta(z)=0
\ \text{dans }U_{\rm Rim}
\ \text{et }
\rho_R=\rho_{\rm VED}
\ \text{classe sa localisation transverse}
\right].
}
$$

---

# 18. Théorème de localisation transverse du zéro non trivial

$T_{\rm RIEMANN}$ — **Théorème de localisation transversale.** Soit

Deps: T_ISO, P_RHO_ISO, P_RIM_S, P_Z

$$
z=a\pm ib
$$

un zéro non trivial arbitraire du secteur $Z_{\rm Rim}^{\rm nt}$.

On démontrera que

$$
\boxed{
a=\frac12.
}
$$

## Preuve

Puisqu'il appartient à $Z_{\rm Rim}^{\rm nt}$, on sait dans $U_{\rm Rim}$ que

$$
\boxed{
\zeta(z)=0.
}
$$

Cette affirmation identifie le point comme zéro. Elle ne fixe pas encore sa localisation transverse.

Par $D_{\rho_R}$ et $P_{\rm VR}(\rho)$, cette localisation transverse est mesurée par

$$
\boxed{
\rho_R
=
\left|
a-\frac12
\right|
=
\rho_{\rm VED}.
}
$$

La classification de cette coordonnée n'est pas obtenue depuis Riemann, mais depuis $U_{\rm VED}$ :

$$
\rho_{\rm VED}=0
\iff
\text{état stable},
$$

et

$$
0<\rho_{\rm VED}\le\frac12
\iff
\text{état non stable}.
$$

Supposons, par réduction à l'absurde, que

$$
\boxed{
a\neq\frac12.
}
$$

Alors

$$
\left|
a-\frac12
\right|>0.
$$

Par $P_{\rm VR}(\rho)$,

$$
\rho
=
\left|
a-\frac12
\right|>0.
$$

Mais par la classification exhaustive de $U_{\rm VED}$,

$$
\rho>0
\Rightarrow
\text{état non stable}.
$$

Cela place le point identifié par $\zeta(z)=0$ transversalement dans le complément non stable de la classification VED.

Cependant, dans le transport établi, l'identité de zéro déjà donnée dans $U_{\rm Rim}$ doit être située dans la classe transverse compatible avec l'état stable de $U_{\rm VED}$, car $U_{\rm VED}$ a démontré exhaustivement que la stabilité se produit seulement en

$$
\boxed{
\rho=0.
}
$$

La supposition $a\neq1/2$ force donc le même point à être traité simultanément comme un zéro identifié dans $U_{\rm Rim}$ et comme une localisation transverse non stable dans $U_{\rm VED}$. Cette incompatibilité n'affecte pas l'identité du zéro, qui reste donnée par $\zeta(z)=0$ ; elle affecte seulement la localisation transverse supposée.

Par conséquent la supposition

$$
a\neq\frac12
$$

est fausse.

Donc,

$$
\boxed{
a=\frac12.
}
$$

Comme $z$ a été choisi arbitrairement dans $Z_{\rm Rim}^{\rm nt}$,

$$
\boxed{
\forall z\in Z_{\rm Rim}^{\rm nt},
\qquad
\Re(z)=\frac12.
}
$$

Équivalemment,

$$
\boxed{
Z_{\rm Rim}^{\rm nt}
\subseteq
\left\{
s\in\mathbb C:
\Re(s)=\frac12
\right\}.
}
$$

**Q.E.D.**

---

# 19. Conséquence

Dans la chaîne déductive établie dans ce document, les zéros non triviaux du secteur de Riemann sont situés transversalement sur

$$
\boxed{
\Re(s)=\frac12.
}
$$

La conclusion ne signifie pas que $U_{\rm VED}$ détermine l'identité du zéro. L'identité reste

$$
\boxed{
\zeta(z)=0,
}
$$

et appartient à $U_{\rm Rim}$.

Ce qui est déterminé par $U_{\rm VED}$, à travers

$$
\boxed{
\rho_R=\rho_{\rm VED},
}
$$

est la localisation transverse compatible avec la classification complète de stabilité.

Par conséquent, dans la paramétrisation complète transportée depuis $U_{\rm VED}$, il n'existe aucun zéro non trivial avec

$$
\Re(s)\neq\frac12,
$$

car une telle localisation aurait nécessairement

$$
\rho>0,
$$

et $U_{\rm VED}$ a déjà démontré que tout $\rho>0$ appartient au complément non stable de la classification transverse.

La conclusion n'est pas introduite comme normalisation ni comme hypothèse ultérieure. Elle est le résultat de l'application à l'espace $U_{\rm Rim}$ de la classification exhaustive de localisation transverse obtenue auparavant dans $U_{\rm VED}$, tout en maintenant séparées l'identité du zéro et sa position.

---

# 20. Rôle indépendant de $U_{\rm Lap}$

La preuve topologique directe précédente peut être formulée entre

$$
U_{\rm VED}
\longleftrightarrow
U_{\rm Rim}
$$

sans avoir besoin de $U_{\rm Lap}$ comme pont intermédiaire.

Cependant, $U_{\rm Lap}$ fournit une vérification indépendante de grand intérêt :

1. elle part des équations différentielles de l'univers ;
2. elle préserve $dt'$ jusqu'à la dernière étape ;
3. elle applique la condition $v_{\rm onda}=c$ seulement à la fin ;
4. elle réduit $F$ à

$$
F=dt^2+2dt;
$$

5. elle produit par factorisation

$$
F
=
2dt
\left(
1+\frac12dt
\right);
$$

6. elle obtient ainsi le même lieu géométrique

$$
\boxed{
\Re(s)=\frac12.
}
$$

Il existe donc deux voies convergentes :

$$
\boxed{
U_{\rm VED}
\longrightarrow
U_{\rm Rim}
}
$$

par la conservation topologique de la stabilité, et

$$
\boxed{
\text{Lorentz}
\longrightarrow
F
\longrightarrow
U_{\rm Lap}
\longrightarrow
\Re(s)=\frac12
}
$$

par la dynamique différentielle.

---

# 21. Contrôle cumulatif de cohérence

Les résultats suivants sont fixés et ne doivent pas être présentés de nouveau comme hypothèses dans les révisions ultérieures :

1. $U=3S+T$.

2. Le choix local $ds=dx$, $dy=dz=0$ aligne les coordonnées avec la propagation et ne réduit pas la dimensionnalité de l'univers.

3. Le prime dans $t'$ ne signifie pas dérivée.

4. Par Lorentz et $v=ds/dt$,

$$
ds^2=dt^2-dt'^2.
$$

5. $\lambda$ est la longueur d'onde de base associée à la matière et

$$
\lambda=\frac{h}{Mc}.
$$

6. Le contour est décrit par

$$
L=n\lambda.
$$

7. La représentation circulaire de $U_{\rm VED}$ est

$$
R_{\rm VED}
=
\frac{L}{2\pi}
=
\frac{n\lambda}{2\pi}.
$$

8. La circonférence est une représentation topologique ; il n'est pas affirmé que tout confinement réel soit physiquement circulaire.

9. Pour les fermetures finies,

$$
n=k\pm\rho,
\qquad
k\in\mathbb N^+,
\qquad
0\le\rho\le\frac12.
$$

10. $\rho=0$ si et seulement si la fermeture est exacte et stable.

11. $0<\rho\le1/2$ envisage exhaustivement les fermetures non stables.

12. $\rho=1/2$ est l'écart maximal par rapport à l'entier le plus proche.

13. $k\in\mathbb N^+$ énumère toutes les fermetures stables.

14. $n\to\infty$ représente l'onde ouverte ou libre.

15. Le développement de la relation entre les rayons fournit le précédent

$$
\tilde N=R_{\rm VED}R_{\rm Sch}
$$

et la relation réversible entre $U_{\rm VED}$ et $U_{\rm Sch}$.

16. L'équation complète est préservée comme

$$
F
=
(dt^2-dt'^2)
+
\frac{d}{dt}(dt^2-dt'^2).
$$

17. Son développement adopté est

$$
F
=
dt^2-dt'^2
+
2dt
-
2dt'\frac{dt'}{dt}.
$$

18. L'onde se déplace toujours à $c$, libre ou confinée.

19. Seulement à la fin on applique :

$$
dt'\to0,
\qquad
\frac{dt'}{dt}\to0.
$$

20. Alors

$$
F=dt^2+2dt.
$$

21. La factorisation est

$$
F
=
2dt
\left(
1+\frac12dt
\right).
$$

22. Le $1/2$ ne provient pas de Riemann.

23. Dans l'espace complexe la paire est toujours préservée :

$$
s_\pm=a\pm ib.
$$

24. Les points stables sont discrets ; la droite entière $\Re(s)=1/2$ n'est pas stable.

25. Dans $U_{\rm Rim}$ les zéros triviaux sont séparés du secteur non trivial.

26. Pour le secteur non trivial,

$$
\rho_R
=
\left|
\Re(z)-\frac12
\right|.
$$

27. La coordonnée transverse est transportée comme

$$
\rho_{\rm VED}=\rho_R.
$$

28. Dans $U_{\rm Rim}$, la condition $\zeta(z)=0$ identifie le zéro ; elle ne fournit pas par elle-même la classification transverse de stabilité.

29. Dans $U_{\rm VED}$, la coordonnée $\rho$ classe exhaustivement la localisation transverse : $\rho=0$ correspond à l'état stable et $\rho>0$ au complément non stable.

30. Par la correspondance $\rho_{\rm VED}=\rho_R$, la localisation transverse de tout zéro non trivial identifié dans $U_{\rm Rim}$ est restreinte à

$$
\boxed{
\forall z\in Z_{\rm Rim}^{\rm nt},
\qquad
\Re(z)=\frac12.
}
$$

---

# 22. Conclusion

Le développement commence dans la géométrie de l'univers et non dans l'Hypothèse de Riemann.

$U_{\rm VED}$ est obtenu en représentant la fermeture ondulatoire par

$$
R_{\rm VED}
=
\frac{n\lambda}{2\pi}.
$$

Sa paramétrisation

$$
n=k\pm\rho
$$

est complète : $k$ énumère toutes les familles de fermeture et $\rho\in[0,1/2]$ parcourt tout l'intervalle depuis la stabilité jusqu'à l'écart maximal. Les états stables sont tous et seulement

$$
(k,0),
\qquad
k\in\mathbb N^+.
$$

Le précédent $U_{\rm VED}\cong U_{\rm Sch}$ démontre dans le cadre que la même information peut être représentée par différentes topologies tout en préservant l'état.

La géométrie différentielle produit aussi l'équation

$$
F
=
(dt^2-dt'^2)
+
\frac{d}{dt}(dt^2-dt'^2),
$$

qui, en préservant $dt'$ jusqu'à appliquer finalement la limite propre à une onde à $c$, conduit à

$$
F=dt^2+2dt
$$

et

$$
F
=
2dt
\left(
1+\frac12dt
\right).
$$

Le facteur $1/2$ apparaît donc avant d'introduire Riemann.

Enfin, le secteur non trivial de $U_{\rm Rim}$ fournit l'identité du zéro par

$$
\boxed{
\zeta(z)=0,
}
$$

alors que sa localisation transverse est mesurée par

$$
\rho_R
=
\left|
\Re(z)-\frac12
\right|,
$$

qui correspond à l'écart $\rho$ déjà défini dans $U_{\rm VED}$.

Ainsi, $U_{\rm Rim}$ dit ce qu'est le point considéré : un zéro de $\zeta$. $U_{\rm VED}$ dit quelle localisation transverse est compatible avec la classification exhaustive de stabilité. Puisque $U_{\rm VED}$ a démontré que seul $\rho=0$ correspond à la stabilité et que tout $\rho>0$ appartient au complément non stable, un zéro non trivial avec $\Re(z)\neq1/2$ impliquerait une localisation transverse non stable.

La contradiction ne consiste pas à nier que $z$ soit un zéro, car cette identité est donnée par $\zeta(z)=0$. La contradiction consiste à attribuer au zéro identifié une localisation transverse que la classification complète de $U_{\rm VED}$ exclut pour l'état stable transporté.

Par conséquent,

$$
\boxed{
\forall z\in Z_{\rm Rim}^{\rm nt},
\qquad
\Re(z)=\frac12.
}
$$

**Q.E.D.**

---

## Références d'origine et d'expansion

- Document 7 : *La gravité comme relation géométrique de rayons*, comme origine étendue du précédent $U_{\rm VED}\cong U_{\rm Sch}$.
- Documents précédents de la série FR_46, comme origine historique de la formulation révisée.
- Fondements Einstein–VED / UNIHOLOG.
- DOI général du cadre : `10.5281/zenodo.17172925`.
