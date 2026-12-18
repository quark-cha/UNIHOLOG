# EN_49: — The discrete-continuous link through equivalence classes

## UNIHOLOG

This document reconstructs the development of EN_49 on the link between the discrete and the continuous, formulated without falsely identifying $\mathbb N$ with $\mathbb R$.

The central point is not that the set of natural numbers and the set of real numbers are equivalent as structures. They are not. The central point is more precise: a discrete construction indexed by $\mathbb N$ and a continuous construction defined over $\mathbb R$ can determine exactly the same mathematical object of $\mathbb R$.

That common object acts as the link.

In EN_49, this link is expressed through families or equivalence classes of the type $U_e$, $U_\pi$, $U_\varphi$, $U_{ñ}$, $U_g$ and, in general form, $U_{f_i}$.

All formulas in this document are written using only `$...$` for inline expressions and `$$...$$` for blocks.

---

## 1. Starting point

Let $\alpha\in\mathbb R$ be a real constant.

The same constant may appear through expressions of different nature.

For example, it may appear as the limit of a sequence:

$$
\lim_{n\to\infty}a_n=\alpha,
$$

where the index $n$ belongs to $\mathbb N$.

It may also appear through a continuous process:

$$
\lim_{dx\to0}Q(F,x,dx)=\alpha,
$$

where $x$ and $dx$ belong to the framework of variation of $\mathbb R$.

The first construction uses a discrete structure:

$$
n=1,2,3,\ldots
$$

The second uses a continuous structure:

$$
dx\to0.
$$

However, if both constructions determine the same value $\alpha$, then both belong to the same class with respect to their value.

The link is not an identity between domains.

The link is the common value.

---

## 2. Fundamental distinction between finite expression, limit process and value

Before defining the classes $U_\alpha$, it is useful to separate three levels.

### 2.1 Finite expression depending on a parameter

An expression such as

$$
\left(1+\frac1n\right)^n
$$

depends on $n$.

For a finite value of $n$, it is generally not equal to its limit.

Therefore,

$$
\left(1+\frac1n\right)^n\neq e
$$

for every finite $n$.

### 2.2 Limit process

The complete process

$$
\lim_{n\to\infty}\left(1+\frac1n\right)^n
$$

does determine exactly $e$.

The finite expression does not belong to $U_e$ as an exact expression, but the complete limit process does belong to $U_e$.

### 2.3 Determined value

The value determined by the process is the mathematical object:

$$
e.
$$

Thus, EN_49 distinguishes:

1. finite approximations;
2. limit processes;
3. exact values determined by those processes.

This distinction prevents confusing a sequence of approximations with the constant itself.

---

## 3. Definition of $U_\alpha$

Let $\alpha\in\mathbb R$.

We define $U_\alpha$ as the set of expressions, definitions, processes or mathematical constructions that determine exactly the value $\alpha$.

Formally:

$$
U_\alpha=
\left\{
A:\operatorname{valor}(A)=\alpha
\right\}.
$$

Here $\operatorname{valor}(A)$ must be understood as the mathematical value determined by $A$, whenever that value is well defined.

If $A$ is an exact expression, then $\operatorname{valor}(A)$ is its direct value.

If $A$ is a limit process, then $\operatorname{valor}(A)$ is the limit, provided that it exists.

For example:

$$
A=\sum_{k=0}^{\infty}\frac1{k!}
$$

determines $e$.

Also:

$$
B=\lim_{n\to\infty}\left(1+\frac1n\right)^n
$$

determines $e$.

Therefore:

$$
A\in U_e
$$

and

$$
B\in U_e.
$$

---

## 4. Associated equivalence relation

For a fixed constant $\alpha\in\mathbb R$, we define the relation:

$$
A\sim_\alpha B
\iff
\operatorname{valor}(A)=\operatorname{valor}(B)=\alpha.
$$

This relation identifies expressions by their common value, not by their syntactic form nor by their procedure of construction.

### Theorem 1 — $\sim_\alpha$ is an equivalence relation

Let $\alpha\in\mathbb R$ and let $U_\alpha$ be the set of constructions that determine $\alpha$. Then $\sim_\alpha$ is an equivalence relation on $U_\alpha$.

### Proof

Reflexivity:

If $A\in U_\alpha$, then

$$
\operatorname{valor}(A)=\alpha.
$$

Therefore:

$$
A\sim_\alpha A.
$$

Symmetry:

If $A\sim_\alpha B$, then:

$$
\operatorname{valor}(A)=\operatorname{valor}(B)=\alpha.
$$

By symmetry of equality:

$$
\operatorname{valor}(B)=\operatorname{valor}(A)=\alpha.
$$

Thus:

$$
B\sim_\alpha A.
$$

Transitivity:

If $A\sim_\alpha B$ and $B\sim_\alpha C$, then:

$$
\operatorname{valor}(A)=\operatorname{valor}(B)=\alpha
$$

and

$$
\operatorname{valor}(B)=\operatorname{valor}(C)=\alpha.
$$

Therefore:

$$
\operatorname{valor}(A)=\operatorname{valor}(C)=\alpha.
$$

Thus:

$$
A\sim_\alpha C.
$$

Hence $\sim_\alpha$ is reflexive, symmetric and transitive. Consequently, it is an equivalence relation.

---

## 5. Link between $\mathbb N$ and $\mathbb R$

Let $\alpha\in\mathbb R$.

Assume that there exists a sequence $(a_n)_{n\in\mathbb N}$ such that:

$$
\lim_{n\to\infty}a_n=\alpha.
$$

Assume also that there exists a continuous process associated with a function $F$ such that:

$$
\lim_{dx\to0}Q(F,x,dx)=\alpha.
$$

Then both constructions belong to $U_\alpha$.

The situation may be represented schematically as:

$$
\mathbb N
\xrightarrow{\ n\to\infty\ }
\alpha
\xleftarrow{\ dx\to0\ }
\mathbb R.
$$

This notation does not mean:

$$
\mathbb N=\mathbb R.
$$

Nor does it mean:

$$
\mathbb N\cong\mathbb R
$$

as sets, topological spaces, fields or ordered structures.

It means only that two procedures defined from different natures can determine the same element $\alpha$ of $\mathbb R$.

### Theorem 2 — Discrete-continuous link

Let $\alpha\in\mathbb R$. If there exists a discrete construction $A_N$ indexed by $\mathbb N$ and a continuous construction $A_R$ defined over $\mathbb R$ such that:

$$
\operatorname{valor}(A_N)=\alpha
$$

and

$$
\operatorname{valor}(A_R)=\alpha,
$$

then:

$$
A_N\sim_\alpha A_R.
$$

Consequently, $A_N$ and $A_R$ belong to the same class $U_\alpha$.

### Proof

By hypothesis:

$$
\operatorname{valor}(A_N)=\alpha
$$

and

$$
\operatorname{valor}(A_R)=\alpha.
$$

Then:

$$
\operatorname{valor}(A_N)=\operatorname{valor}(A_R)=\alpha.
$$

By definition of $\sim_\alpha$:

$$
A_N\sim_\alpha A_R.
$$

Therefore:

$$
A_N,A_R\in U_\alpha.
$$

This proves the claim.

---

## 6. Application to $e$

The constant $e$ is a central example because it appears naturally both in discrete constructions and in continuous characterizations.

### 6.1 Discrete construction

Consider the sequence:

$$
a_n=\left(1+\frac1n\right)^n,
\qquad n\in\mathbb N.
$$

Then:

$$
\lim_{n\to\infty}\left(1+\frac1n\right)^n=e.
$$

The construction is indexed by discrete values:

$$
n=1,2,3,\ldots
$$

The value $e$ appears as the limit when:

$$
n\to\infty.
$$

Therefore:

$$
\mathbb N
\xrightarrow{\ n\to\infty\ }
e.
$$

This expression does not state that $e\in\mathbb N$.

It states that a sequence indexed by $\mathbb N$ determines, in the limit, an element of $\mathbb R$.

### 6.2 Construction by series

One also has:

$$
e=\sum_{k=0}^{\infty}\frac1{k!}.
$$

This representation also has a discrete structure, since it is indexed by $k\in\mathbb N$.

The determined object is the same:

$$
\sum_{k=0}^{\infty}\frac1{k!}=e.
$$

### 6.3 Continuous characterization

Consider the function:

$$
f(x)=e^x.
$$

Its derivative is defined by:

$$
f'(x)=
\lim_{dx\to0}
\frac{f(x+dx)-f(x)}{dx}.
$$

Substituting:

$$
f'(x)=
\lim_{dx\to0}
\frac{e^{x+dx}-e^x}{dx}.
$$

Factoring:

$$
f'(x)=
e^x
\lim_{dx\to0}
\frac{e^{dx}-1}{dx}.
$$

The base $e$ is characterized by:

$$
\lim_{dx\to0}
\frac{e^{dx}-1}{dx}=1.
$$

Therefore:

$$
\frac{d}{dx}e^x=e^x.
$$

In particular:

$$
e=e^1.
$$

Here $e$ appears within a continuous structure, linked to the differential limit:

$$
dx\to0.
$$

Thus:

$$
\mathbb R
\xrightarrow{\ dx\to0\ }
e.
$$

### 6.4 Class $U_e$

We define:

$$
U_e=
\left\{
E_i:\operatorname{valor}(E_i)=e
\right\}.
$$

Examples of elements of $U_e$ are:

$$
\lim_{n\to\infty}\left(1+\frac1n\right)^n,
$$

$$
\sum_{k=0}^{\infty}\frac1{k!},
$$

$$
\exp(1),
$$

$$
\int_1^e\frac1x\,dx=1
$$

as an indirect characterization of $e$, that is, $e$ is the unique positive real number satisfying:

$$
\int_1^e\frac1x\,dx=1.
$$

These expressions do not all have the same form. Some are limits, others are series, others are functional values and others are implicit characterizations.

However, all of them determine $e$.

Therefore, they belong to the same class $U_e$.

### 6.5 Known $U_e$ and unknown $U_e$

The total set $U_e$ can be conceptually divided into two regions:

$$
U_e=U_e^{\mathrm{known}}\cup U_e^{\mathrm{unknown}}.
$$

Here $U_e^{\mathrm{known}}$ represents the expressions already identified, verified or accepted as determinations of $e$ within a given mathematical framework.

For example:

$$
\exp(1)\in U_e^{\mathrm{known}}.
$$

Also:

$$
\sum_{k=0}^{\infty}\frac1{k!}\in U_e^{\mathrm{known}}.
$$

And:

$$
\lim_{n\to\infty}\left(1+\frac1n\right)^n\in U_e^{\mathrm{known}}.
$$

By contrast, $U_e^{\mathrm{unknown}}$ denotes the expressions not yet discovered, not classified or not proved to be equivalent to $e$.

This division is not ontological but epistemological.

The value $e$ does not change because an expression is known or unknown.

What changes is our catalogue of recognized expressions.

### 6.6 Enumeration of expressions

If a formal language with a finite or countable alphabet and effective syntactic rules is fixed, the set of finite expressions of that language is countable.

Therefore, they can be syntactically enumerated:

$$
E_1,E_2,E_3,\ldots
$$

However, not every syntactic expression determines a real value.

And there is not always a general procedure that decides, for any sufficiently rich expression, whether:

$$
\operatorname{valor}(E_i)=e.
$$

Therefore, there may exist a syntactic enumeration of candidates without a complete and effective classification of $U_e$.

This observation separates three things:

1. enumerating possible expressions;
2. evaluating well-defined expressions;
3. proving membership in $U_e$.

### Corollary 1 — The known catalogue is partial

The set $U_e^{\mathrm{known}}$ does not necessarily exhaust $U_e$.

### Proof

By definition, $U_e^{\mathrm{known}}$ contains the expressions whose membership in $U_e$ has been recognized within a given framework.

But the definition of $U_e$ does not require its elements to be known to us. It only requires that they determine $e$.

Therefore, unless a complete characterization of the language and of all its values is proved, one cannot conclude that:

$$
U_e^{\mathrm{known}}=U_e.
$$

Hence the known catalogue must be treated as partial.

---

## 7. Application to $\pi$

The constant $\pi$ also appears as a link between discrete and continuous constructions.

### 7.1 Discrete series

A classical representation is:

$$
\pi=
4\sum_{k=0}^{\infty}
\frac{(-1)^k}{2k+1}.
$$

Equivalently:

$$
\pi=
\lim_{n\to\infty}
4\sum_{k=0}^{n}
\frac{(-1)^k}{2k+1}.
$$

This construction is indexed by:

$$
n\in\mathbb N.
$$

Thus:

$$
\mathbb N
\xrightarrow{\ n\to\infty\ }
\pi.
$$

### 7.2 Continuous integral

One also has:

$$
\pi=
4\int_0^1
\frac1{1+x^2}\,dx.
$$

The integral is constructed by partitions of a real interval and the refinement of those partitions.

In terms of scale:

$$
\Delta x\to0.
$$

Thus:

$$
\mathbb R
\xrightarrow{\ \Delta x\to0\ }
\pi.
$$

### 7.3 Class $U_\pi$

We define:

$$
U_\pi=
\left\{
P_i:\operatorname{valor}(P_i)=\pi
\right\}.
$$

Then the following belong to $U_\pi$:

$$
4\sum_{k=0}^{\infty}
\frac{(-1)^k}{2k+1},
$$

$$
4\int_0^1
\frac1{1+x^2}\,dx,
$$

$$
\frac{C}{d}
$$

when $C$ is the length of a Euclidean circumference and $d$ its diameter.

These expressions are not identical as procedures, but they are equivalent with respect to the value they determine.

Therefore:

$$
\mathbb N
\xrightarrow{\ n\to\infty\ }
\pi
\xleftarrow{\ \Delta x\to0\ }
\mathbb R.
$$

### Corollary 2 — $\pi$ as invariant of representations

The constant $\pi$ acts as an invariant between geometric, analytic, integral and serial representations.

### Proof

All the previous expressions determine the same value $\pi$ under their respective hypotheses.

By definition of $U_\pi$:

$$
P_i\in U_\pi
\iff
\operatorname{valor}(P_i)=\pi.
$$

Therefore, all of them belong to the same equivalence class.

---

## 8. Application to $\varphi$

Let $\varphi$ be the golden ratio:

$$
\varphi=
\frac{1+\sqrt5}{2}.
$$

This constant admits an exact algebraic definition:

$$
\varphi^2=\varphi+1.
$$

It also appears as the limit of quotients of Fibonacci numbers.

Let $(F_n)$ be the sequence defined by:

$$
F_0=0,
$$

$$
F_1=1,
$$

and

$$
F_{n+1}=F_n+F_{n-1}.
$$

Then:

$$
\lim_{n\to\infty}
\frac{F_{n+1}}{F_n}
=\varphi.
$$

The construction by Fibonacci is discrete, since it depends on $n\in\mathbb N$.

The algebraic construction belongs to the real field.

We define:

$$
U_\varphi=
\left\{
\Phi_i:\operatorname{valor}(\Phi_i)=\varphi
\right\}.
$$

Then:

$$
\frac{1+\sqrt5}{2}\in U_\varphi
$$

and

$$
\lim_{n\to\infty}
\frac{F_{n+1}}{F_n}\in U_\varphi.
$$

Again:

$$
\mathbb N
\xrightarrow{\ n\to\infty\ }
\varphi
\xleftarrow{\ \mathrm{algebra}\ }
\mathbb R.
$$

The previous notation is schematic: it does not state that real algebra is a differential process. It only indicates that $\varphi$ can be determined both from a discrete recurrence and from an exact equation in $\mathbb R$.

---

## 9. On $U_{ñ}$

In EN_49, the need appears to represent the conceptual passage between a natural index $n$ and an extended, interpolated or represented form in a continuous environment. For this purpose, the notation $ñ$ is introduced.

The rigorous interpretation must be careful.

One must not state that a natural number $n$ is identical to a continuous real.

One may consider an inclusion map:

$$
\iota:\mathbb N\to\mathbb R
$$

given by:

$$
\iota(n)=n.
$$

This inclusion allows each natural number to be seen as a particular real number, but it does not turn $\mathbb N$ into $\mathbb R$.

One may also consider an interpolation or extension of a discrete sequence.

If one has a sequence:

$$
a:\mathbb N\to\mathbb R,
$$

one may seek a function:

$$
\tilde a:\mathbb R_{\ge 0}\to\mathbb R
$$

such that:

$$
\tilde a(n)=a_n
$$

for every $n\in\mathbb N$.

In this context, $ñ$ does not represent an equality between the discrete and the continuous. It represents a controlled extension, coding or interpolation.

We therefore define:

$$
U_{ñ}=
\left\{
N_i:\operatorname{valor}(N_i)=ñ
\right\},
$$

provided that $ñ$ has previously been defined within the system.

### Observation

$U_{ñ}$ must not be used as proof that $\mathbb N$ and $\mathbb R$ are equivalent.

It must be used as a family of representations of a concrete extension or image of a discrete index within a broader construction.

---

## 10. On $U_g$

Let $g$ be a real magnitude determined by a model.

For example, if $g$ represents local gravitational acceleration, then it must not simply be treated as an absolute universal constant, because its value depends on location, height and the physical model used.

In an idealized local framework one may fix:

$$
g\approx 9.80665\,\mathrm{m/s^2}.
$$

If the framework fixes an exact or conventional value of $g$, then one may define:

$$
U_g=
\left\{
G_i:\operatorname{valor}(G_i)=g
\right\}.
$$

A possible dynamical expression is:

$$
s(t)=s_0+v_0t-\frac12gt^2.
$$

From it one obtains:

$$
\frac{d^2s}{dt^2}=-g.
$$

It may also appear through an idealized law of gravitation:

$$
g=\frac{GM}{r^2},
$$

under the hypotheses of central mass $M$, distance $r$ and gravitational constant $G$.

Both expressions belong to $U_g$ only if they determine the same value of $g$ within the same physical framework and under the same conditions.

### Rigorous warning

It is not correct to state without conditions that all expressions containing the symbol $g$ belong to the same class.

Only those expressions that determine exactly the same value fixed by the model belong to $U_g$.

---

## 11. Differentiation and integration as limit processes

Differentiation and integration appear in EN_49 as two complementary ways of operating with limits.

### 11.1 Differentiation

The derivative is defined by:

$$
f'(x)=
\lim_{dx\to0}
\frac{f(x+dx)-f(x)}{dx}.
$$

This process takes a variation:

$$
dx
$$

and studies its behavior when:

$$
dx\to0.
$$

The derivative expresses an instantaneous rate of change.

### 11.2 Integration

The definite integral may be constructed as the limit of Riemann sums:

$$
\int_a^b f(x)\,dx
=
\lim_{n\to\infty}
\sum_{k=1}^{n}
f(\xi_k)\Delta x_k.
$$

Here a finite sum indexed by:

$$
k=1,2,\ldots,n.
$$

appears.

The passage to the continuum is carried out through the refinement:

$$
n\to\infty
$$

and

$$
\max_k\Delta x_k\to0.
$$

Thus, the integral joins a discrete structure of sums with a continuous object of area or accumulation.

### 11.3 Fundamental theorem of calculus

If $f$ is continuous on $[a,b]$ and one defines:

$$
F(x)=\int_a^x f(t)\,dt,
$$

then:

$$
F'(x)=f(x)
$$

for every $x\in(a,b)$.

Moreover, if $F$ is an antiderivative of $f$, then:

$$
\int_a^b f(x)\,dx=F(b)-F(a).
$$

This result connects differentiation and integration.

Differentiation studies local variation.

Integration reconstructs global accumulation.

In EN_49, this relation reinforces the idea that apparently opposite processes can be compatible within the same structure.

---

## 12. Exact classes and limit classes

To avoid ambiguity, it is useful to distinguish two subfamilies:

$$
U_\alpha^{\mathrm{exact}}
=
\left\{
A:\operatorname{valor}(A)=\alpha
\right\}
$$

and

$$
U_\alpha^{\mathrm{limit}}
=
\left\{
(A_n):\lim_{n\to\infty}A_n=\alpha
\right\}.
$$

This notation requires care.

A complete limit process may be an exact expression of $\alpha$.

But the finite terms of the process are not, in general, exact expressions of $\alpha$.

Thus:

$$
\lim_{n\to\infty}A_n\in U_\alpha^{\mathrm{exact}}
$$

if the limit exists and equals $\alpha$.

But:

$$
A_n\notin U_\alpha^{\mathrm{exact}}
$$

for finite $n$, unless for some particular reason $A_n=\alpha$.

Therefore, one may write more finely:

$$
U_\alpha=
U_\alpha^{\mathrm{direct}}
\cup
U_\alpha^{\mathrm{limit}}
\cup
U_\alpha^{\mathrm{implicit}}
\cup
U_\alpha^{\mathrm{functional}},
$$

where the categories may overlap.

---

## 13. Generalization to $U_{f_i}$

So far constants have been considered. But the idea can be generalized to functions.

Let $f_i:D\to C$ be a function defined on a domain $D$ with codomain $C$.

We define:

$$
U_{f_i}
=
\left\{
F_j:
\operatorname{valor}(F_j)=f_i
\right\},
$$

where $\operatorname{valor}(F_j)=f_i$ means that $F_j$ determines the same function as $f_i$ on the relevant domain.

More explicitly:

$$
F_j\in U_{f_i}
\iff
\forall x\in D,\ F_j(x)=f_i(x).
$$

If one works with functions defined almost everywhere, distributions, equivalence classes of functions or restricted domains, the corresponding equality criterion must be declared.

### Example

Let:

$$
f(x)=e^x.
$$

Then the following belong to $U_f$:

$$
x\mapsto e^x,
$$

$$
x\mapsto \sum_{k=0}^{\infty}\frac{x^k}{k!},
$$

and the solution of the differential problem:

$$
y'=y,
$$

$$
y(0)=1.
$$

These three representations determine the same function on $\mathbb R$.

Therefore, they belong to the same class $U_f$.

### Theorem 3 — Functional equivalence

Let $D$ be a domain and let $F,G:D\to C$. If:

$$
\forall x\in D,\ F(x)=G(x),
$$

then $F$ and $G$ belong to the same functional equivalence class.

### Proof

By hypothesis, $F$ and $G$ have the same value at each point of $D$.

Therefore, they determine the same function as a relation between elements of $D$ and elements of $C$.

Thus:

$$
F\sim_f G.
$$

This proves the claim.

---

## 14. Main theorems and corollaries

### Theorem 4 — Value invariant

Let $\alpha\in\mathbb R$. If $A$ and $B$ are well-defined mathematical constructions and:

$$
\operatorname{valor}(A)=\operatorname{valor}(B)=\alpha,
$$

then $A$ and $B$ are equivalent with respect to $U_\alpha$.

### Proof

This is immediate by the definition of $\sim_\alpha$.

### Corollary 3 — Distinction of procedure

Two expressions may belong to the same class $U_\alpha$ without being the same procedure.

### Proof

Membership in $U_\alpha$ requires equality of value, not syntactic equality nor equality of method.

Therefore, if two different procedures determine $\alpha$, both belong to $U_\alpha$ even though they remain different procedures.

### Corollary 4 — No structural equivalence between $\mathbb N$ and $\mathbb R$

The existence of a discrete-continuous link for a constant $\alpha$ does not imply that $\mathbb N$ and $\mathbb R$ are equivalent as structures.

### Proof

From the fact that:

$$
\lim_{n\to\infty}a_n=\alpha
$$

and

$$
\lim_{dx\to0}Q(F,x,dx)=\alpha
$$

it follows only that both constructions determine the same value $\alpha$.

No structural bijection, homeomorphism, field isomorphism, equivalence of complete order or equality between $\mathbb N$ and $\mathbb R$ follows from this.

Therefore, the valid conclusion is common membership in $U_\alpha$, not identity between domains.

---

## 15. Conjectures and extensions

The following ideas must be treated as conjectures or research programs, not as theorems proved in this document.

### Conjecture 1 — Open growth of $U_\alpha^{\mathrm{known}}$

For mathematically rich constants such as $e$, $\pi$ and $\varphi$, the set of known expressions that determine them may grow indefinitely with new frameworks, new identities and new translations between theories.

This does not state that $U_\alpha$ is literally inexhaustible in every fixed formal language.

It states that, in mathematical practice, the recognized catalogue of expressions may be expanded without the value $\alpha$ changing.

### Conjecture 2 — Compatibility nodes

Constants such as $e$, $\pi$ and $\varphi$ may be interpreted as compatibility nodes between different regions of mathematics.

For example, $\pi$ connects geometry, analysis, trigonometry, series and integration.

$e$ connects growth, differential calculus, series, discrete limits and differential equations.

$\varphi$ connects algebra, recurrences, proportions and limits of sequences.

This reading is structural and conceptual. It does not replace the particular proofs of each identity.

### Conjecture 3 — UNIHOLOG extension

In the UNIHOLOG framework, each family $U_{f_i}$ may be studied as a network of equivalent expressions that reveals connections between discrete, continuous, algebraic, geometric, dynamical and physical domains.

The demonstrable part consists in verifying, case by case, that two expressions determine the same object.

The conjectural part consists in interpreting the complete network as an architecture of compatibility between theories.

---

## 16. Final synthesis

EN_49 does not state that $\mathbb N$ and $\mathbb R$ are the same.

It states something subtler and mathematically defensible:

$$
\mathbb N
\xrightarrow{\ n\to\infty\ }
\alpha
\xleftarrow{\ dx\to0\ }
\mathbb R
$$

when there exist discrete and continuous constructions that determine the same $\alpha\in\mathbb R$.

The constant $\alpha$ acts as an invariant.

The class $U_\alpha$ gathers the expressions that determine that same value.

In the case of $e$:

$$
\mathbb N
\xrightarrow{\ n\to\infty\ }
e
\xleftarrow{\ dx\to0\ }
\mathbb R.
$$

In the case of $\pi$:

$$
\mathbb N
\xrightarrow{\ n\to\infty\ }
\pi
\xleftarrow{\ \Delta x\to0\ }
\mathbb R.
$$

In the case of $\varphi$:

$$
\mathbb N
\xrightarrow{\ n\to\infty\ }
\varphi
\xleftarrow{\ \mathrm{algebra}\ }
\mathbb R.
$$

In the general case:

$$
U_{f_i}
=
\left\{
F_j:\forall x\in D,\ F_j(x)=f_i(x)
\right\}.
$$

The power of EN_49 lies in carefully distinguishing:

1. domain of construction;
2. procedure;
3. expression;
4. limit process;
5. exact value;
6. equivalence class;
7. conjectural interpretation.

With this separation, the bridge between discrete and continuous ceases to be a vague claim and becomes a rigorous structure:

different paths can preserve the same object.

That common object is the link.
