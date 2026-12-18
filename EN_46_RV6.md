# EN_46_00: PROOF OF THE RIEMANN HYPOTHESIS — LATEST REVISION: 46-RV6
## Proof of the Riemann Hypothesis through the geometric-topological stability theorem and solution spaces

**Verification project for the original document:** [DEMUESTRA / ES_46_RV6](https://estradad.es/teorias/pdf/DEMUESTRA/proyectos/ES_46_RV6/).

DEMUESTRA contains the verification project for the original Spanish document. The same project is shared by all translations and has no separate language versions.

In this work, Víctor Estrada Díaz claims to have proved the Riemann Hypothesis and established it as a theorem.

**Framework:** Einstein–VED · UNIHOLOG  
**Author:** Víctor Estrada Díaz  
**Document character:** final self-contained version of the deductive development presenting the proof of the Riemann Hypothesis in order to establish it as a theorem.  
**Methodological principle:** a definition is introduced once; a demonstrated proposition remains established and may later be used without reopening its proof. If a conclusion follows from the established propositions, it is affirmed with the corresponding logical force.

---

# 0. Reading rule and logical notation

This document uses the following convention:

- $D_X$: definition.
- $A_X$: antecedent established outside this document and cited as a starting point.
- $P_X$: proposition demonstrated within the development.
- $T_X$: theorem obtained from previous propositions.
- $\therefore$: therefore.

A demonstrated proposition does not later become a hypothesis again. It may be cited as an antecedent by means of its identifier.

---

# 1. Universe, coordinates, and differential geometry

## 1.1. Universe

$D_U$ — The physical universe considered is represented as

$$
\boxed{
U=3S+T.
}
$$

No spatial dimension is eliminated.

## 1.2. Local choice of the propagation direction

Let there be a wave which, at a given point, propagates along a spatial direction. It is legitimate to orient the coordinate axes locally so that the $x$ axis coincides with the instantaneous direction of propagation.

Then, for that infinitesimal displacement,

$$
dy=0,
\qquad
dz=0,
$$

and

$$
ds=dx.
$$

$P_{\rm COORD}$ — This choice does not reduce $3S$ to one dimension. It only aligns one coordinate with the local direction of propagation.

---

# 2. Meaning of $t'$ and Lorentz relation

## 2.1. Essential convention about the prime

$D_{t'}$ — The prime in $t'$ **does not mean derivative**.

$t'$ represents the proper temporal coordinate of the observed system with respect to the observer in the Lorentz transformation. Consequently, $dt'$ is the differential of the proper time of the observed system.

When a derivative is necessary, it will be written explicitly, for example,

$$
\frac{dt'}{dt}.
$$

## 2.2. Lorentz antecedent

$A_{\rm L}$ — For relative velocity $v$,

$$
dt'
=
dt
\sqrt{
1-\frac{v^2}{c^2}
}.
$$

We define the observed longitudinal velocity as

$$
\boxed{
v=\frac{ds}{dt}.
}
$$

In natural units,

$$
c=1.
$$

Therefore,

$$
dt'^2
=
dt^2-ds^2,
$$

and we obtain

$$
\boxed{
P_{\rm ST}:
\qquad
ds^2=dt^2-dt'^2.
}
$$

Equivalently,

$$
\boxed{
ds^2=(dt-dt')(dt+dt').
}
$$

These two expressions are the same geometric relation written in two forms.

---

# 3. First and second order: velocity and acceleration

The first spatial derivative with respect to $t$ is

$$
\boxed{
P_v:
\qquad
\frac{ds}{dt}=v.
}
$$

When $v$ is constant,

$$
\frac{d^2s}{dt^2}=0.
$$

The second derivative is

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

Within the Einstein–VED framework, the presence of matter is associated with wave confinement and with the existence of dynamics that are not purely linear; acceleration expresses the variation of the velocity regime.

The geometry therefore defines a differential structure in $t$, $t'$ and their variations. A second geometry is not added from outside in order to introduce dynamics.

---

# 4. Base wave, closure length, and radius $R_{\rm VED}$

## 4.1. Base wavelength

$D_\lambda$ — Let $\lambda$ be the base wavelength associated with the matter considered.

From the Planck and Einstein relations,

$$
E=\frac{hc}{\lambda},
$$

$$
E=Mc^2,
$$

we obtain

$$
Mc^2=\frac{hc}{\lambda},
$$

and therefore

$$
\boxed{
\lambda=\frac{h}{Mc}.
}
$$

## 4.2. Contour length

$D_L$ — Let $L$ be the total length of the spatial contour traversed by a confined wave; it is the wave's closure perimeter.

Here $\lambda$ is the strictly positive Compton wavelength of the matter under consideration, and $n=L/\lambda$ is the exact number of cycles contained in the contour: it is neither an approximation nor a rounded value. Exact phase closure requires this number to be a positive integer.

We define

$$
\boxed{
L=n\lambda.
}
$$

In the finite-closure domain under consideration,

$$
n\in[1,\infty).
$$

**The contour length of a closed wave is always strictly positive: $L>0$.** Both the number of wavelengths contained in the contour and the Compton wavelength are positive. By the preceding relation, their product is positive; a zero-length contour does not represent a closed material wave in this framework.

## 4.3. Construction of $U_{\rm VED}$

$D_{R_{\rm VED}}$ — The contour of length $L$ is topologically represented by a two-dimensional circumference of equal length:

$$
2\pi R_{\rm VED}=L.
$$

Therefore,

$$
\boxed{
R_{\rm VED}
=
\frac{L}{2\pi}
=
\frac{n\lambda}{2\pi}.
}
$$

The claim is not that the real physical confinement in $3S+T$ necessarily has circular form. The circumference is a precise topological projection that preserves the length $L$ and allows closure properties to be analyzed.

Thus,

$$
\boxed{
U_{\rm VED}(\text{wave})
=
U_{\rm VED}(\text{closed},\text{open})
=
U_{\rm VED}(R_{\rm VED})
=
U_{\rm VED}(L,R_{\rm VED}).
}
$$

$P_{\rm VED}(\mathrm{Inv})$ — The circular representation preserves $L$, $\lambda$, $n$ and, as will be defined immediately, $\rho$. For that reason it does not create stability: it makes it visible.

---

# 5. Closed waves, open waves, and stability

## 5.1. Closed wave

For every positive finite $n$,

$$
L=n\lambda<\infty,
$$

and there exists a finite representation contour.

The fact of being closed **does not imply** stability.

## 5.2. Open wave

The open or free wave corresponds to the limit

$$
\boxed{
n\to\infty.
}
$$

Then,

$$
L\to\infty,
$$

$$
R_{\rm VED}\to\infty.
$$

There is no finite spatial contour of return:

$$
\boxed{
n\to\infty
\iff
L\to\infty
\iff
R_{\rm VED}\to\infty
\iff
\text{open or free wave}.
}
$$

Within the framework, the free wave corresponds to energy.

---

# 6. Complete closure coordinates: $k$ and $\rho$

## 6.1. Nearest integer and distance

$D_k$ — Let $k\in\mathbb N^+$ be the nearest positive integer, serving as the center of a closure family.

$D_\rho$ — Let

$$
\boxed{
\rho
=
\operatorname{dist}(n,\mathbb N^+).
}
$$

Here $\rho$ is the **minimum distance from $n$ to the nearest positive integer $k$**, not the distance to an arbitrarily chosen integer. Therefore, $\rho=|n-k|$. This distance measures how far the cycle count departs from exact integer phase closure.

By definition of distance to the nearest integer,

$$
\boxed{
0\le\rho\le\frac12.
}
$$

Every finite closure is represented as

$$
\boxed{
n=k\pm\rho,
\qquad
k\in\mathbb N^+,
\qquad
0\le\rho\le\frac12.
}
$$

Only branches satisfying $n\ge1$ are considered.

At the point exactly equidistant between two integers, $\rho=1/2$; the two neighboring labels represent the same boundary.

Then

$$
\boxed{
L(k,\rho)
=
(k\pm\rho)\lambda,
}
$$

and

$$
\boxed{
R_{\rm VED}(k,\rho)
=
\frac{(k\pm\rho)\lambda}{2\pi}.
}
$$

## 6.2. Fundamental concept: stability of matter as a closed wave

**Basic rule of $U_{\rm VED}$: the only stable value is $\rho=0$. Every value of $\rho$ in the interval $(0,1/2]$ corresponds to an unstable closure.**

In this framework, matter is represented as a wave with positive Compton wavelength $\lambda$, closed along a contour of length $L=n\lambda$. The number $n$ counts how many wavelengths that contour contains. Writing $L=n\lambda$ describes its length, but does not by itself establish its stability.

**Stability requires a positive integer number of cycles.** When $n=k\in\mathbb N^+$, the complete path contains exactly an integer number of wavelengths: the wave returns to the same point in the same phase, the contour is $L=k\lambda$, and the distance to the nearest integer is zero. This is stable closure.

If $n$ is real and non-integer, the path does not contain an integer number of cycles. The wave does not return exactly in phase, leaving a phase mismatch relative to integer closure. In this framework's classification, that mismatch causes the instability and destructive time evolution of non-integer closure. Its minimum distance to the nearest integer is positive and belongs to the classification interval $(0,1/2]$.

**Between two consecutive positive integers, every closure is unstable.** If $j$ denotes the lower integer of the interval, any cycle count satisfying $j<n<j+1$ lies strictly between the integer closures at its endpoints: it does not close exactly in phase, and its minimum distance to the nearest integer is positive. There is no stable value in the open interval between those integers. The integer endpoints do have zero distance and correspond to stable closures.

The open interval describes the values of $n$, not those of $\rho$. Here the letter $j$ denotes the lower endpoint; $k$ retains its meaning as the positive integer nearest to $n$. As the interval is traversed, $k$ may be either endpoint, but the rule remains unchanged: zero distance to the integer means stability; positive distance means instability.

**This distinction is the basis of stability and instability in $U_{\rm VED}$.** It is established in the wave universe before any correspondence with other spaces; it is neither a subsequently added condition nor a definition obtained from Riemann. Subsequent correspondences must preserve this original classification.

If

$$
\rho=0,
$$

then

$$
n=k,
$$

and

$$
L=k\lambda.
$$

The contour contains an integer number of cycles and the return occurs exactly in phase.

Therefore,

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
\text{exact in-phase closure}
\iff
\text{stable state}.
}
$$

For

$$
0<\rho\le\frac12,
$$

the closure is finite but non-integer. There is a phase mismatch relative to exact closure:

$$
\boxed{
P_{\rm VED}(I):
\qquad
0<\rho\le\frac12
\iff
\text{unstable closure}.
}
$$

The endpoint

$$
\boxed{
\rho=\frac12
}
$$

is the maximum possible deviation from the nearest integer.

---

# 7. Completeness of $U_{\rm VED}$

The preceding parametrization is exhaustive.

For every finite cycle count $n\ge1$, there is a nearest positive integer

$$
k\in\mathbb N^+
$$

and a minimum distance $\rho=|n-k|$, with

$$
\rho\in\left[0,\frac12\right]
$$

such that

$$
n=k\pm\rho.
$$

Therefore, there is no finite closure outside this classification.

$D_{\mathcal E_{\rm VED}}$ — The set of stable-closure parameters is defined from the declared domain and the zero-phase-mismatch criterion:

$$
\mathcal E_{\rm VED}
=\{(k,\rho):k\in\mathbb N^+,\rho\in[0,1/2],\rho=0\}.
$$

$P_{\rm VED}(K_E)$ — For $\rho=0$,

$$
\boxed{
\mathcal E_{\rm VED}
=
\{(k,0):k\in\mathbb N^+\}.
}
$$

All the integers

$$
k=1,2,3,\ldots
$$

enumerate all stability cases without omitting any.

For each positive Compton wavelength $\lambda$, the complete set of stable values corresponds to all $k\in\mathbb N^+$, with $n=k$ and $L=k\lambda$. Each pair $(k,0)$ represents a possible, stable material closure in the parametrization of $U_{\rm VED}$. Conversely, every stable closure has an exact positive integer cycle count and is therefore represented by one of those pairs. This completeness concerns every stable closure allowed by the model, not the presence of every value of $k$ in nature.

The complementary case is likewise determined: if the exact cycle count $n>0$ is not an integer, its distance to the nearest positive integer is strictly positive. There is a phase mismatch; the contour does not close exactly in phase and, by the criterion of $U_{\rm VED}$, is unstable. This is neither rounding of $n$ nor a choice of classification.

For every positive integer $k$, the contour $L=k\lambda$ contains an integer number of cycles and closes exactly in phase. By the criterion of $U_{\rm VED}$, its phase mismatch is zero:

$$
\forall k\in\mathbb N^+,\qquad n=k\Rightarrow\rho=0.
$$

The enumeration is countable and mathematically complete: it covers every positive integer value allowed by the parametrization. It does not assert that all these values occur in nature, nor require observing each one to establish the stability criterion.

As physical assignments of the Einstein–VED framework, the author states:

- k=2 defines universal gravity.
- k=4 gives the closure of all protons.
- k=137 gives the electron's spherical surface closure.

These assignments are distinct from the enumeration result: they are physical interpretations of the framework, not consequences of the equality alone between integer closure and zero phase mismatch.

$D_{\rm Particion}$ — The admissible finite closures and their unstable sector are expressed through the domain and criterion already established:

$$
U_{\rm VED}^{\rm cerrado}
=\{(k,\rho):k\in\mathbb N^+,\rho\in[0,1/2]\}.
$$

$$
\mathcal I_{\rm VED}
=\{(k,\rho):k\in\mathbb N^+,\rho\in[0,1/2],\rho>0\}.
$$

$P_{\rm VED}(K_I)$ — For $\rho=1/2$, the same $k$ enumerate all maximum-deviation boundaries.

$P_{\rm VED}(R_C)$ — For each family $k$,

$$
0\le\rho\le\frac12
$$

spans the entire continuum between exact closure and maximum deviation.

Therefore,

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

and, adding the limit $n\to\infty$, the open wave is also included.

There is no fourth wave class with respect to closure that has not been considered.

---

# 8. Topological precedent: $U_{\rm VED}\leftrightarrow U_{\rm Sch}$

The geometric result of the relation between radii, developed in greater detail in Document 7, is reproduced here as an internal antecedent of the framework.

$A_7$ — In that document the geometric constant is established:

$$
\boxed{
\tilde N
=
R_{\rm VED}R_{\rm Sch}.
}
$$

Therefore,

$$
\boxed{
R_{\rm Sch}
=
\frac{\tilde N}{R_{\rm VED}},
}
$$

and

$$
\boxed{
R_{\rm VED}
=
\frac{\tilde N}{R_{\rm Sch}}.
}
$$

For positive radii, the map

$$
\Phi_{\tilde N}:
R_{\rm VED}
\mapsto
\frac{\tilde N}{R_{\rm VED}}
$$

is bijective, continuous, and its inverse has the same form. In that domain,

$$
\boxed{
P_{\rm VS}:
\qquad
U_{\rm VED}\cong U_{\rm Sch}.
}
$$

This result demonstrates that the same physical information can be represented in different topologies through a reversible transformation.

In that development of the relation between radii, the gravitational function of the framework depends on the closure $n$ and satisfies

$$
\boxed{
G(2)=G,
}
$$

whereas for a free wave

$$
\boxed{
\lim_{n\to\infty}G(n)=0.
}
$$

Thus, within the framework, the state $n=2$ fixes the observed universal gravitation and the free-wave limit contributes no gravitational response.

The purpose of this section is not to use $U_{\rm Sch}$ to obtain Riemann, but to establish a demonstrated precedent: it is possible to transport information between topologies while preserving the represented state.

---

# 9. Complete differential equation of the universe

We now return to the already demonstrated geometry:

$$
P_{\rm ST}:
\qquad
ds^2=dt^2-dt'^2.
$$

The dynamic equation is constructed by preserving the differential relation and its variation with respect to $t$:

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

$dt'$ is not eliminated before developing the expression.

Developing with respect to $t$ in the notation adopted in this framework,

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

The only prime present in $dt'$ continues to mean proper time of the observed; the derivative appears only in the explicit quotient $dt'/dt$.

---

# 10. Wave-specific condition and final reduction of $F$

The wave travels locally at $c$ whether it is free or confined:

$$
\boxed{
P_W:
\qquad
v_{\rm onda}=c.
}
$$

In natural units,

$$
c=1.
$$

Since

$$
v=\frac{ds}{dt},
$$

for the wave

$$
\frac{ds}{dt}=1.
$$

This implies numerical equality of the propagation differentials in those units,

$$
ds=dt,
$$

without asserting that space and time are the same entity.

By Lorentz,

$$
dt'
=
dt
\sqrt{
1-\frac{v^2}{c^2}
}.
$$

In the limit of the wave,

$$
v\to c,
$$

we obtain

$$
\boxed{
dt'\to0.
}
$$

In the adopted development, in that same limit,

$$
dt'^2\to0,
$$

and

$$
\frac{dt'}{dt}\to0.
$$

Only now do we apply these conditions to $P_{F1}$:

$$
\boxed{
P_{F2}:
\qquad
F=dt^2+2dt.
}
$$

Factoring,

$$
dt^2+2dt
=
2dt
\left(
1+\frac12dt
\right),
$$

so that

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

The factor

$$
\boxed{
\frac12
}
$$

appears algebraically in the factorization of $F$.

It does not come from Riemann.  
It is not introduced as a chosen normalization.  
It is not obtained by previously assuming the critical line.

---

## 10.1. Geometric origin of the factor $1/2$

This is the central step.

We start from the exact dynamics

$$
\boxed{
\mathcal F
=
(ds)^2
+
\frac{d}{dt}\left[(ds)^2\right].
}
$$

The derivative of a quadratic function satisfies

$$
\boxed{
\frac{d}{dt}\left[(ds)^2\right]
=
2ds\frac{d(ds)}{dt}.
}
$$

Thus,

$$
\mathcal F
=
(ds)^2
+
2ds\frac{d(ds)}{dt}.
$$

We factor out $2ds$:

$$
(ds)^2
=
2ds\left(\frac12ds\right).
$$

Therefore,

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

The factor

$$
\boxed{
\frac12
}
$$

arises algebraically from the quadratic nature of the differential.

It has not been introduced from Riemann.

It has not been introduced as a normalization chosen to obtain the critical line.

---

## 10.2. Shifted spectral operator

The preceding factorization naturally defines the operator

$$
\boxed{
\mathcal D
=
\frac{d}{dt}+\frac12.
}
$$

From this point onward, $t$ is understood as the normalized time coordinate of $U_{\rm Lap}$.

Let an elementary mode be

$$
\boxed{
ds(t)=ds_0e^{\mu t}.
}
$$

Then

$$
\frac{d(ds)}{dt}
=
\mu ds.
$$

Applying $\mathcal D$,

$$
\mathcal D[ds]
=
\left(\mu+\frac12\right)ds.
$$

We define the spectral eigenvalue of $\mathcal D$ as

$$
\boxed{
s=\mu+\frac12.
}
$$

Equivalently:

$$
\boxed{
\mu=s-\frac12.
}
$$

---

## 10.3. Stability in the shifted coordinate

The physical amplitude of a stable state neither grows nor decreases secularly.

In the shifted modal variable $\mu$, this requires

$$
\boxed{
\Re(\mu)=0.
}
$$

Therefore,

$$
\boxed{
\mu_\pm(k,\rho)
=
\pm i\,b(k,\rho).
}
$$

Since

$$
s=\frac12+\mu,
$$

we obtain

$$
\boxed{
s_\pm(k,\rho)
=
\frac12
\pm i\,b(k,\rho).
}
$$

Therefore,

$$
\boxed{
\Re[s_\pm(k,\rho)]
=
\frac12.
}
$$

The $1/2$ comes from the operator shift.

The imaginary part comes from the periodicity of closure.

---

## 10.4. Complete spectral family

Substituting the periodicity,

$$
b(k,\rho)
=
\frac{2\pi}
{(k\pm\rho)\lambda},
$$

we obtain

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

This is the family of spectral solutions of the regulated system within the adopted geometric parametrization.

---

## 10.5. All stable states

Stable states correspond to

$$
\boxed{
\rho=0.
}
$$

Then

$$
T_k=k\lambda
$$

and

$$
b_k=
\frac{2\pi}{k\lambda}.
$$

Therefore,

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

Hence,

$$
\boxed{
\forall k\in\mathbb N^+,\qquad
\Re[s_{Z,\pm}(k)]
=
\frac12.
}
$$

---

# 11. Construction of $U_{\rm Lap}$

Once the differential equations with respect to $t$ have been set out, their Laplace representation can be constructed.

$D_{\rm Lap}$ — The complex spectral coordinate is written while always preserving the conjugate pair:

$$
\boxed{
s_\pm
=
a\pm ib.
}
$$

The real part and the imaginary part fulfill distinct functions.

From $P_{F3}$ the central algebraic displacement is obtained:

$$
\boxed{
a=\frac12
}
$$

as the geometric locus of the regulator.

The imaginary part is obtained from the phase periodicity of the closure.

For a contour

$$
T(k,\rho)
=
(k\pm\rho)\lambda
$$

in units $c=1$, the fundamental phase condition is

$$
e^{\pm ibT}=1.
$$

For one fundamental turn,

$$
bT=2\pi.
$$

Therefore,

$$
\boxed{
b(k,\rho)
=
\frac{2\pi}
{(k\pm\rho)\lambda}.
}
$$

For stable closures,

$$
\rho=0,
$$

we have

$$
\boxed{
b_k
=
\frac{2\pi}{k\lambda}.
}
$$

and the stable image is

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

$P_{\rm Lap}(Z)$ — All stable states of $U_{\rm VED}$ appear as discrete points of the line

$$
\Re(s)=\frac12.
$$

The complete line is not the set of stable states. It may contain points that do not correspond to any stable $k$. Stability corresponds to the discrete points enumerated by $k$.

---

# 12. What is established before Riemann

Up to this point, the following propositions have been demonstrated within the development:

$$
P_{\rm VED}(E):
\quad
\rho=0
\iff
\text{stable state}.
$$

$$
P_{\rm VED}(\mathrm{Completo}):
\quad
(k,\rho)
\text{ exhaustively contemplates all finite closures.}
$$

$$
P_{\rm VED}(K_E):
\quad
k\in\mathbb N^+
\text{ enumerates all stable states.}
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

None of these propositions is reopened in the following sections.

---

# 13. Definition of the space $U_{\rm Rim}$

$D_{\rm Rim}$ — Let

$$
z=a\pm ib
$$

be the complex coordinate in which the Riemann zeta function is studied.

The zeta function is initially defined by

$$
\zeta(s)
=
\sum_{n=1}^{\infty}\frac1{n^s}
$$

for $\Re(s)>1$ and is meromorphically continued to the complex plane, with a simple pole at

$$
\boxed{s=1.}
$$

Its zeros are divided into two sectors.

## 13.1. Trivial sector

The trivial zeros are

$$
\boxed{
Z_{\rm Rim}^{\rm triv}
=
\{-2,-4,-6,\ldots\}
=
\{-2m:m\in\mathbb N^+\}.
}
$$

This sector is completely enumerated and is not the object of the Riemann Hypothesis.

## 13.2. Non-trivial sector

We define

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

Therefore, for an arbitrary non-trivial zero,

$$
\boxed{
z=a\pm ib,
\qquad
0<a<1.
}
$$

Riemann's functional equation introduces the transverse symmetry

$$
a
\longleftrightarrow
1-a.
$$

The fixed axis of this reflection is

$$
\boxed{
a=\frac12.
}
$$

---

# 14. Topological partition of $U_{\rm Rim}$

For the non-trivial sector we define the transverse distance to the axis of symmetry:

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

Since

$$
0<a<1,
$$

it follows that

$$
\boxed{
0\le\rho_R<\frac12,
}
$$

with $\rho_R=1/2$ reached only as the boundary of the strip.

Introducing a branch $\varepsilon=\pm1$,

$$
\boxed{
a
=
\frac12+\varepsilon\rho_R.
}
$$

Therefore every point of the critical strip can be written as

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

The transverse transformation has an explicit inverse:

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

## 14.1. Prior global isomorphism between the topological universes

The correspondence is not restricted to stable values, nor is it constructed to select zeros. It acts on the complete set of admissible transverse values in both universes.

$D_f$ — Let

$$
U_{\rm VED}^{\rho}
=
\left\{x:\rho_{\rm VED}(x)\in[0,\tfrac12]\right\}
$$

and

$$
U_{\rm Rim}^{\rho}
=
\left\{z:\rho_R(z)\in[0,\tfrac12]\right\}.
$$

We define the global transformation

$$
\boxed{
f:U_{\rm VED}^{\rho}\longrightarrow U_{\rm Rim}^{\rho}
}
$$

as the transformation of the complete topological value whose transverse coordinate is $\rho$. This definition neither imposes an advance formula for $a=\Re(z)$ nor presupposes $a=1/2$.

$D_{fInv}$ — We define the inverse transformation

$$
\boxed{
f^{-1}:U_{\rm Rim}^{\rho}\longrightarrow U_{\rm VED}^{\rho}.
}
$$

For every value in both universes, we require

$$
\boxed{
f^{-1}(f(x))=x,
\qquad
f(f^{-1}(z))=z.
}
$$

$T_{\rm ISO}$ — **Prior global isomorphism theorem.** The maps $f$ and $f^{-1}$ are mutually inverse on the complete transverse universes. They therefore establish a topological isomorphism

$$
\boxed{
U_{\rm VED}^{\rho}\cong U_{\rm Rim}^{\rho}.
}
$$

Deps: D_f, D_fInv

This theorem is established before applying the stability classification and holds for $\rho=0$ and every $0<\rho\le1/2$.

$P_{\rm RHO\_ISO}$ — The transverse coordinate is preserved in both directions of the isomorphism:

$$
\boxed{
\rho_R(f(x))=\rho_{\rm VED}(x),
\qquad
\rho_{\rm VED}(f^{-1}(z))=\rho_R(z).
}
$$

Deps: T_ISO

Consequently, every property expressed through $\rho$ is transported for all values. In particular,

$$
\rho=0
\iff
\text{stable class},
$$

and

$$
0<\rho\le\frac12
\iff
\text{unstable class}
$$

are preserved by both $f$ and $f^{-1}$. This preservation follows from the global isomorphism; it is not a condition added only to the zeros.

---

$P_{\rm RIM}(S)$ — By preservation of $\rho$ through $f$ and $f^{-1}$,

$$
\boxed{
\forall z\in U_{\rm Rim},
\qquad
\operatorname{Stable}_{\rm Rim}(z)
\iff
\rho_R(z)=0.
}
$$

Therefore, there is no stable value in $U_{\rm Rim}$ with $\rho_R(z)\neq0$. In particular, by the construction of $Z_{\rm Rim}^{\rm nt}$,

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

# 15. Direct topological correspondence $U_{\rm VED}\leftrightarrow U_{\rm Rim}$

In $U_{\rm VED}$ the transverse structure around each integer is

$$
k+\rho
\longleftrightarrow
k-\rho.
$$

The fixed point is

$$
\rho=0.
$$

In $U_{\rm Rim}$ the transverse structure is

$$
\frac12+\rho_R
\longleftrightarrow
\frac12-\rho_R.
$$

The fixed point is

$$
\rho_R=0.
$$

We define the transverse map

$$
\boxed{
R_\rho:
[0,\tfrac12]_{\rm VED}
\longrightarrow
[0,\tfrac12]_{\rm Rim}
}
$$

by

$$
\boxed{
R_\rho(\rho)=\rho_R=\rho.
}
$$

Its inverse is

$$
\boxed{
R_\rho^{-1}(\rho_R)=\rho_R.
}
$$

Moreover,

$$
\left|
R_\rho(\rho_1)-R_\rho(\rho_2)
\right|
=
|\rho_1-\rho_2|.
$$

Therefore $R_\rho$ preserves transverse distance.

It is established that:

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

This relation does not redefine stability in Riemann. Stability is known previously from $U_{\rm VED}$ and is transported through the conserved coordinate.

---

# 16. Transport of stability

By $P_{\rm VED}(E)$,

$$
\rho_{\rm VED}=0
\iff
\text{stable state}.
$$

By $P_{\rm VR}(\rho)$,

$$
\rho_{\rm VED}
=
\left|
a-\frac12
\right|.
$$

Therefore,

$$
\boxed{
P_{\rm VR}(E):
\qquad
\text{stable state}
\iff
\left|
a-\frac12
\right|
=
0.
}
$$

Hence,

$$
\boxed{
\text{stable state}
\iff
a=\frac12.
}
$$

The stability information is not deduced from Riemann; it is transported from $U_{\rm VED}$.

---

# 17. Identity of the zero and transverse location

Up to this point two different pieces of information intervene and must not be confused.

In $U_{\rm Rim}$, the condition

$$
\boxed{
\zeta(z)=0
}
$$

determines what the point considered is: a zero of the zeta function.

For the non-trivial sector,

$$
\boxed{
z\in Z_{\rm Rim}^{\rm nt}
}
$$

means, by definition,

$$
\boxed{
\zeta(z)=0,
\qquad
0<\Re(z)<1.
}
$$

This condition identifies the zero, but does not by itself introduce the transverse classification of stability. Writing

$$
z=a\pm ib,
$$

its transverse position with respect to the fixed axis of the functional symmetry is measured by

$$
\boxed{
\rho_R
=
\left|
a-\frac12
\right|.
}
$$

On the other hand, $U_{\rm VED}$ does not decide whether a point of $U_{\rm Rim}$ is or is not a zero of $\zeta$. That identity belongs to $U_{\rm Rim}$ through $\zeta(z)=0$.

What $U_{\rm VED}$ contributes is the exhaustive classification of the transverse coordinate:

$$
\boxed{
\rho=0
\iff
\text{stable state},
}
$$

and

$$
\boxed{
0<\rho\le\frac12
\iff
\text{non-stable state}.
}
$$

By $P_{\rm VR}(\rho)$,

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

The two logical functions are therefore separated:

$$
\boxed{
U_{\rm Rim}:
\qquad
\zeta(z)=0
\quad
\text{identifies the zero},
}
$$

whereas

$$
\boxed{
U_{\rm VED}:
\qquad
\rho
\quad
\text{exhaustively classifies its transverse location}.
}
$$

Consequently, for a zero already identified in $U_{\rm Rim}$, the pending question is not whether it is a zero, but what transverse value $\rho_R$ it may occupy under the classification transported from $U_{\rm VED}$.

It is established that:

$$
\boxed{
P_Z:
\qquad
z\in Z_{\rm Rim}^{\rm nt}
\Rightarrow
\left[
\zeta(z)=0
\ \text{in }U_{\rm Rim}
\ \text{and }
\rho_R=\rho_{\rm VED}
\ \text{classifies its transverse location}
\right].
}
$$

---

# 18. Theorem of transverse location of the non-trivial zero

$T_{\rm RIEMANN}$ — **Transverse-location theorem.** Let

Deps: T_ISO, P_RHO_ISO, P_RIM_S, P_Z

$$
z=a\pm ib
$$

be an arbitrary non-trivial zero of the sector $Z_{\rm Rim}^{\rm nt}$.

It will be proved that

$$
\boxed{
a=\frac12.
}
$$

## Proof

Because it belongs to $Z_{\rm Rim}^{\rm nt}$, it is known in $U_{\rm Rim}$ that

$$
\boxed{
\zeta(z)=0.
}
$$

This assertion identifies the point as a zero. It does not yet fix its transverse location.

By $D_{\rho_R}$ and $P_{\rm VR}(\rho)$, that transverse location is measured by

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

The classification of that coordinate is not obtained from Riemann, but from $U_{\rm VED}$:

$$
\rho_{\rm VED}=0
\iff
\text{stable state},
$$

and

$$
0<\rho_{\rm VED}\le\frac12
\iff
\text{non-stable state}.
$$

Suppose, by reduction to absurdity, that

$$
\boxed{
a\neq\frac12.
}
$$

Then

$$
\left|
a-\frac12
\right|
>0.
$$

By $P_{\rm VR}(\rho)$,

$$
\rho
=
\left|
a-\frac12
\right|
>0.
$$

But by the exhaustive classification of $U_{\rm VED}$,

$$
\rho>0
\Rightarrow
\text{non-stable state}.
$$

This places the point identified by $\zeta(z)=0$ transversely in the non-stable complement of the VED classification.

However, within the established transport, the identity of zero already given in $U_{\rm Rim}$ must be located in the transverse class compatible with the stable state of $U_{\rm VED}$, because $U_{\rm VED}$ has exhaustively demonstrated that stability occurs only at

$$
\boxed{
\rho=0.
}
$$

The supposition $a\neq1/2$ therefore forces the same point to be treated simultaneously as a zero identified in $U_{\rm Rim}$ and as a non-stable transverse location in $U_{\rm VED}$. That incompatibility does not affect the identity of the zero, which remains given by $\zeta(z)=0$; it affects only the supposed transverse location.

Therefore the supposition

$$
a\neq\frac12
$$

is false.

Hence,

$$
\boxed{
a=\frac12.
}
$$

Since $z$ was chosen arbitrarily in $Z_{\rm Rim}^{\rm nt}$,

$$
\boxed{
\forall z\in Z_{\rm Rim}^{\rm nt},
\qquad
\Re(z)=\frac12.
}
$$

Equivalently,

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

# 19. Consequence

Within the deductive chain established in this document, the non-trivial zeros of the Riemann sector are transversely located at

$$
\boxed{
\Re(s)=\frac12.
}
$$

The conclusion does not mean that $U_{\rm VED}$ determines the identity of the zero. The identity remains

$$
\boxed{
\zeta(z)=0,
}
$$

and belongs to $U_{\rm Rim}$.

What is determined by $U_{\rm VED}$, through

$$
\boxed{
\rho_R=\rho_{\rm VED},
}
$$

is the transverse location compatible with the complete classification of stability.

Therefore, within the complete parametrization transported from $U_{\rm VED}$, there is no non-trivial zero with

$$
\Re(s)\neq\frac12,
$$

because such a location would necessarily have

$$
\rho>0,
$$

and $U_{\rm VED}$ has already demonstrated that every $\rho>0$ belongs to the non-stable complement of the transverse classification.

The conclusion is not introduced as a normalization or as a later hypothesis. It is the result of applying to the space $U_{\rm Rim}$ the exhaustive classification of transverse location previously obtained in $U_{\rm VED}$, while keeping the identity of the zero and its position separate.

---

# 20. Independent role of $U_{\rm Lap}$

The previous direct topological proof can be formulated between

$$
U_{\rm VED}
\longleftrightarrow
U_{\rm Rim}
$$

without needing $U_{\rm Lap}$ as an intermediate bridge.

However, $U_{\rm Lap}$ provides an independent verification of great interest:

1. it starts from the differential equations of the universe;
2. it preserves $dt'$ until the last step;
3. it applies the condition $v_{\rm onda}=c$ only at the end;
4. it reduces $F$ to

$$
F=dt^2+2dt;
$$

5. it produces by factorization

$$
F
=
2dt
\left(
1+\frac12dt
\right);
$$

6. it thus obtains the same geometric locus

$$
\boxed{
\Re(s)=\frac12.
}
$$

Therefore there are two converging paths:

$$
\boxed{
U_{\rm VED}
\longrightarrow
U_{\rm Rim}
}
$$

through the topological conservation of stability, and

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

through differential dynamics.

---

# 21. Cumulative consistency control

The following results are fixed and must not be presented again as hypotheses in later revisions:

1. $U=3S+T$.

2. The local choice $ds=dx$, $dy=dz=0$ aligns coordinates with propagation and does not reduce the dimensionality of the universe.

3. The prime in $t'$ does not mean derivative.

4. By Lorentz and $v=ds/dt$,

$$
ds^2=dt^2-dt'^2.
$$

5. $\lambda$ is the base wavelength associated with matter and

$$
\lambda=\frac{h}{Mc}.
$$

6. The contour is described by

$$
L=n\lambda.
$$

7. The circular representation of $U_{\rm VED}$ is

$$
R_{\rm VED}
=
\frac{L}{2\pi}
=
\frac{n\lambda}{2\pi}.
$$

8. The circumference is a topological representation; it is not claimed that every real confinement is physically circular.

9. For finite closures,

$$
n=k\pm\rho,
\qquad
k\in\mathbb N^+,
\qquad
0\le\rho\le\frac12.
$$

10. $\rho=0$ if and only if the closure is exact and stable.

11. $0<\rho\le1/2$ exhaustively contemplates non-stable closures.

12. $\rho=1/2$ is the maximum deviation with respect to the nearest integer.

13. $k\in\mathbb N^+$ enumerates all stable closures.

14. $n\to\infty$ represents the open or free wave.

15. The development of the relation between radii provides the precedent

$$
\tilde N=R_{\rm VED}R_{\rm Sch}
$$

and the reversible relation between $U_{\rm VED}$ and $U_{\rm Sch}$.

16. The complete equation is preserved as

$$
F
=
(dt^2-dt'^2)
+
\frac{d}{dt}(dt^2-dt'^2).
$$

17. Its adopted development is

$$
F
=
dt^2-dt'^2
+
2dt
-
2dt'\frac{dt'}{dt}.
$$

18. The wave always travels at $c$, free or confined.

19. Only at the end is the following applied:

$$
dt'\to0,
\qquad
\frac{dt'}{dt}\to0.
$$

20. Then

$$
F=dt^2+2dt.
$$

21. The factorization is

$$
F
=
2dt
\left(
1+\frac12dt
\right).
$$

22. The $1/2$ does not come from Riemann.

23. In complex space the pair is always preserved:

$$
s_\pm=a\pm ib.
$$

24. The stable points are discrete; not the entire line $\Re(s)=1/2$ is stable.

25. In $U_{\rm Rim}$ the trivial zeros are separated from the non-trivial sector.

26. For the non-trivial sector,

$$
\rho_R
=
\left|
\Re(z)-\frac12
\right|.
$$

27. The transverse coordinate is transported as

$$
\rho_{\rm VED}=\rho_R.
$$

28. In $U_{\rm Rim}$, the condition $\zeta(z)=0$ identifies the zero; it does not by itself provide the transverse classification of stability.

29. In $U_{\rm VED}$, the coordinate $\rho$ exhaustively classifies transverse location: $\rho=0$ corresponds to the stable state and $\rho>0$ to the non-stable complement.

30. By the correspondence $\rho_{\rm VED}=\rho_R$, the transverse location of every non-trivial zero identified in $U_{\rm Rim}$ is restricted to

$$
\boxed{
\forall z\in Z_{\rm Rim}^{\rm nt},
\qquad
\Re(z)=\frac12.
}
$$

---

# 22. Conclusion

The development begins in the geometry of the universe and not in the Riemann Hypothesis.

$U_{\rm VED}$ is obtained by representing wave closure through

$$
R_{\rm VED}
=
\frac{n\lambda}{2\pi}.
$$

Its parametrization

$$
n=k\pm\rho
$$

is complete: $k$ enumerates all closure families and $\rho\in[0,1/2]$ runs through the entire interval from stability to maximum deviation. The stable states are all and only

$$
(k,0),
\qquad
k\in\mathbb N^+.
$$

The precedent $U_{\rm VED}\cong U_{\rm Sch}$ demonstrates within the framework that the same information can be represented through different topologies while preserving the state.

Differential geometry also produces the equation

$$
F
=
(dt^2-dt'^2)
+
\frac{d}{dt}(dt^2-dt'^2),
$$

which, preserving $dt'$ until finally applying the limit proper to a wave at $c$, leads to

$$
F=dt^2+2dt
$$

and

$$
F
=
2dt
\left(
1+\frac12dt
\right).
$$

The factor $1/2$ therefore appears before introducing Riemann.

Finally, the non-trivial sector of $U_{\rm Rim}$ provides the identity of the zero through

$$
\boxed{
\zeta(z)=0,
}
$$

whereas its transverse location is measured by

$$
\rho_R
=
\left|
\Re(z)-\frac12
\right|,
$$

which corresponds to the deviation $\rho$ already defined in $U_{\rm VED}$.

Thus, $U_{\rm Rim}$ says what the point considered is: a zero of $\zeta$. $U_{\rm VED}$ says what transverse location is compatible with the exhaustive classification of stability. Since $U_{\rm VED}$ has demonstrated that only $\rho=0$ corresponds to stability and that every $\rho>0$ belongs to the non-stable complement, a non-trivial zero with $\Re(z)\neq1/2$ would imply a non-stable transverse location.

The contradiction does not consist in denying that $z$ is a zero, because that identity is given by $\zeta(z)=0$. The contradiction consists in attributing to the identified zero a transverse location that the complete classification of $U_{\rm VED}$ excludes for the transported stable state.

Therefore,

$$
\boxed{
\forall z\in Z_{\rm Rim}^{\rm nt},
\qquad
\Re(z)=\frac12.
}
$$

**Q.E.D.**

---

## References of origin and expansion

- Document 7: *Gravity as a geometric relation of radii*, as the expanded origin of the precedent $U_{\rm VED}\cong U_{\rm Sch}$.
- Previous documents of the EN_46 series, as the historical origin of the revised formulation.
- Einstein–VED / UNIHOLOG foundations.
- General DOI of the framework: `10.5281/zenodo.17172925`.
