# PT_46_00: DEMONSTRAÇÃO DA HIPÓTESE DE RIEMANN — ÚLTIMA REVISÃO: 46-RV6
## Demonstração da Hipótese de Riemann mediante o teorema geométrico-topológico de estabilidade e os espaços de soluções

**Projeto de verificação do documento original:** [DEMUESTRA / ES_46_RV6](https://estradad.es/teorias/pdf/DEMUESTRA/proyectos/ES_46_RV6/).

DEMUESTRA contém o projeto de verificação do documento original em espanhol. O projeto é comum a todas as traduções e não dispõe de versões linguísticas distintas.

Neste desenvolvimento, Víctor Estrada Díaz reivindica a demonstração da Hipótese de Riemann e o seu estabelecimento como teorema.

**Quadro:** Einstein–VED · UNIHOLOG  
**Autor:** Víctor Estrada Díaz  
**Caráter do documento:** versão final autónoma do desenvolvimento dedutivo que apresenta a demonstração da Hipótese de Riemann para a estabelecer como teorema.  
**Princípio metodológico:** uma definição é introduzida uma única vez; uma proposição demonstrada fica estabelecida e pode ser utilizada posteriormente sem reabrir a sua demonstração. Se uma conclusão decorre das proposições estabelecidas, é afirmada com a força lógica correspondente.

---

# 0. Regra de leitura e notação lógica

Este documento utiliza a seguinte convenção:

- $D_X$: definição.
- $A_X$: resultado anterior estabelecido fora deste documento e citado como ponto de partida.
- $P_X$: proposição demonstrada no desenvolvimento.
- $T_X$: teorema obtido a partir de proposições anteriores.
- $\therefore$: portanto.

Uma proposição demonstrada não volta posteriormente a ser uma hipótese. Pode ser citada como resultado anterior através do seu identificador.

---

# 1. Universo, coordenadas e geometria diferencial

## 1.1. Universo

$D_U$ — O universo físico considerado representa-se como

$$
\boxed{
U=3S+T.
}
$$

Não se elimina nenhuma dimensão espacial.

## 1.2. Escolha local da direção de propagação

Considere-se uma onda que, num determinado ponto, se propaga numa direção espacial. É legítimo orientar localmente os eixos de coordenadas de modo que o eixo $x$ coincida com a direção instantânea de propagação.

Então, para esse deslocamento infinitesimal,

$$
dy=0,
\qquad
dz=0,
$$

e

$$
ds=dx.
$$

$P_{\rm COORD}$ — Esta escolha não reduz $3S$ a uma dimensão. Apenas alinha uma coordenada com a direção local de propagação.

---

# 2. Significado de $t'$ e relação de Lorentz

## 2.1. Convenção essencial sobre o apóstrofo

$D_{t'}$ — O apóstrofo de $t'$ **não significa derivada**.

$t'$ representa a coordenada temporal própria do sistema observado relativamente ao observador na transformação de Lorentz. Consequentemente, $dt'$ é o diferencial do tempo próprio do sistema observado.

Quando for necessária uma derivada, será escrita explicitamente, por exemplo,

$$
\frac{dt'}{dt}.
$$

## 2.2. Resultado anterior de Lorentz

$A_{\rm L}$ — Para uma velocidade relativa $v$,

$$
dt'
=
dt
\sqrt{
1-\frac{v^2}{c^2}
}.
$$

Definimos a velocidade longitudinal observada como

$$
\boxed{
v=\frac{ds}{dt}.
}
$$

Em unidades naturais,

$$
c=1.
$$

Portanto,

$$
dt'^2
=
dt^2-ds^2,
$$

e obtemos

$$
\boxed{
P_{\rm ST}:
\qquad
ds^2=dt^2-dt'^2.
}
$$

Equivalentemente,

$$
\boxed{
ds^2=(dt-dt')(dt+dt').
}
$$

Estas duas expressões são a mesma relação geométrica escrita de duas formas.

---

# 3. Primeira e segunda ordem: velocidade e aceleração

A primeira derivada espacial em relação a $t$ é

$$
\boxed{
P_v:
\qquad
\frac{ds}{dt}=v.
}
$$

Quando $v$ é constante,

$$
\frac{d^2s}{dt^2}=0.
$$

A segunda derivada é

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

No quadro Einstein–VED, a presença de matéria associa-se ao confinamento da onda e à existência de uma dinâmica não puramente linear; a aceleração exprime a variação do regime de velocidade.

A geometria define, portanto, uma estrutura diferencial em $t$, $t'$ e nas suas variações. Não se acrescenta exteriormente uma segunda geometria para introduzir a dinâmica.

---

# 4. Onda de base, comprimento de fecho e raio $R_{\rm VED}$

## 4.1. Comprimento de onda de base

$D_\lambda$ — Seja $\lambda$ o comprimento de onda de base associado à matéria considerada.

A partir das relações de Planck e Einstein,

$$
E=\frac{hc}{\lambda},
$$

$$
E=Mc^2,
$$

obtém-se

$$
Mc^2=\frac{hc}{\lambda},
$$

e, portanto,

$$
\boxed{
\lambda=\frac{h}{Mc}.
}
$$

## 4.2. Comprimento do contorno

$D_L$ — Seja $L$ o comprimento total do contorno espacial percorrido por uma onda confinada; é o perímetro de fecho da onda.

Aqui, $\lambda$ é o comprimento de onda de Compton da matéria considerada, estritamente positivo, e $n=L/\lambda$ é o número exato de ciclos contidos no contorno: não é uma aproximação nem um arredondamento. O fecho exato em fase exige que esse número seja um inteiro positivo.

Definimos

$$
\boxed{
L=n\lambda.
}
$$

No domínio de fechos finitos considerado,

$$
n\in[1,\infty).
$$

**O comprimento do contorno de uma onda fechada é sempre estritamente positivo: $L>0$.** Tanto o número de comprimentos de onda contidos no contorno como o comprimento de onda de Compton são positivos. Pela relação anterior, o seu produto é positivo; um contorno de comprimento nulo não representa uma onda material fechada neste quadro.

## 4.3. Construção de $U_{\rm VED}$

$D_{R_{\rm VED}}$ — O contorno de comprimento $L$ representa-se topologicamente por uma circunferência bidimensional de igual comprimento:

$$
2\pi R_{\rm VED}=L.
$$

Portanto,

$$
\boxed{
R_{\rm VED}
=
\frac{L}{2\pi}
=
\frac{n\lambda}{2\pi}.
}
$$

A afirmação não é que o confinamento físico real em $3S+T$ tenha necessariamente forma circular. A circunferência é uma projeção topológica precisa que conserva o comprimento $L$ e permite analisar as propriedades do fecho.

Assim,

$$
\boxed{
U_{\rm VED}(\text{onda})
=
U_{\rm VED}(\text{fechada},\text{aberta})
=
U_{\rm VED}(R_{\rm VED})
=
U_{\rm VED}(L,R_{\rm VED}).
}
$$

$P_{\rm VED}(\mathrm{Inv})$ — A representação circular conserva $L$, $\lambda$, $n$ e, como se definirá adiante, $\rho$. Por isso, não cria a estabilidade: torna-a visível.

---

# 5. Ondas fechadas, ondas abertas e estabilidade

## 5.1. Onda fechada

Para todo $n$ finito positivo,

$$
L=n\lambda<\infty,
$$

e existe um contorno finito de representação.

O facto de estar fechada **não implica** estabilidade.

## 5.2. Onda aberta

A onda aberta ou livre corresponde ao limite

$$
\boxed{
n\to\infty.
}
$$

Então,

$$
L\to\infty,
$$

$$
R_{\rm VED}\to\infty.
$$

Não existe um contorno espacial finito de retorno:

$$
\boxed{
n\to\infty
\iff
L\to\infty
\iff
R_{\rm VED}\to\infty
\iff
\text{onda aberta ou livre}.
}
$$

No quadro, a onda livre corresponde a energia.

---

# 6. Coordenadas completas de fecho: $k$ e $\rho$

## 6.1. Inteiro mais próximo e distância

$D_k$ — Seja $k\in\mathbb N^+$ o inteiro positivo mais próximo que serve de centro de uma família de fechos.

$D_\rho$ — Seja

$$
\boxed{
\rho
=
\operatorname{dist}(n,\mathbb N^+).
}
$$

Aqui, $\rho$ é a **distância mínima de $n$ ao inteiro positivo mais próximo $k$**, não a distância a um inteiro escolhido arbitrariamente. Portanto, $\rho=|n-k|$. Esta distância mede quanto o número de ciclos se afasta do fecho inteiro e exato em fase.

Por definição de distância ao inteiro mais próximo,

$$
\boxed{
0\le\rho\le\frac12.
}
$$

Todo fecho finito se representa como

$$
\boxed{
n=k\pm\rho,
\qquad
k\in\mathbb N^+,
\qquad
0\le\rho\le\frac12.
}
$$

Consideram-se apenas os ramos que satisfazem $n\ge1$.

No ponto exatamente equidistante de dois inteiros, $\rho=1/2$; as duas etiquetas vizinhas representam a mesma fronteira.

Então

$$
\boxed{
L(k,\rho)
=
(k\pm\rho)\lambda,
}
$$

e

$$
\boxed{
R_{\rm VED}(k,\rho)
=
\frac{(k\pm\rho)\lambda}{2\pi}.
}
$$

## 6.2. Conceito primordial: estabilidade da matéria como onda fechada

**Regra básica de $U_{\rm VED}$: o único valor estável é $\rho=0$. Todo valor de $\rho$ no intervalo $(0,1/2]$ corresponde a um fecho não estável.**

A matéria representa-se neste quadro como uma onda de comprimento de onda de Compton positivo $\lambda$, fechada num contorno de comprimento $L=n\lambda$. O número $n$ conta quantos comprimentos de onda contém esse contorno. Escrever $L=n\lambda$ descreve o seu comprimento, mas não basta, por si só, para afirmar a sua estabilidade.

**A estabilidade exige um número inteiro positivo de ciclos.** Quando $n=k\in\mathbb N^+$, o percurso completo contém exatamente um número inteiro de comprimentos de onda: a onda regressa ao mesmo ponto na mesma fase, o contorno é $L=k\lambda$ e a distância ao inteiro mais próximo é zero. Este é o fecho estável.

Se $n$ é real não inteiro, o percurso não contém um número inteiro de ciclos. A onda não regressa exatamente em fase e permanece um desfasamento relativamente ao fecho inteiro. Na classificação deste quadro, esse desfasamento é a origem da instabilidade e da evolução destrutiva no tempo do fecho não inteiro. A sua distância mínima ao inteiro mais próximo é positiva e pertence ao intervalo $(0,1/2]$ da classificação.

**Entre dois inteiros positivos consecutivos, todo fecho é não estável.** Se $j$ designa o inteiro inferior do intervalo, qualquer número de ciclos que satisfaça $j<n<j+1$ está estritamente entre os fechos inteiros dos extremos: não fecha exatamente em fase e a sua distância mínima ao inteiro mais próximo é positiva. No intervalo aberto entre esses inteiros não existe qualquer valor estável. Os extremos inteiros têm distância zero e correspondem a fechos estáveis.

O intervalo aberto descreve os valores de $n$, não os valores de $\rho$. Aqui, a letra $j$ designa o extremo inferior; $k$ conserva o significado de inteiro positivo mais próximo de $n$. Ao percorrer o intervalo, $k$ pode ser um ou outro extremo, mas a regra não muda: distância zero ao inteiro significa estabilidade; distância positiva significa não estabilidade.

**Esta distinção é a base da estabilidade e da instabilidade em $U_{\rm VED}$.** Estabelece-se no universo da onda antes de qualquer correspondência com outros espaços; não é uma condição acrescentada posteriormente nem uma definição obtida a partir de Riemann. As correspondências posteriores devem conservar esta classificação de origem.

Se

$$
\rho=0,
$$

então

$$
n=k,
$$

e

$$
L=k\lambda.
$$

O contorno contém um número inteiro de ciclos e o retorno ocorre exatamente em fase.

Portanto,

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
\text{fecho exato em fase}
\iff
\text{estado estável}.
}
$$

Para

$$
0<\rho\le\frac12,
$$

o fecho é finito mas não inteiro. Existe desfasamento relativamente ao fecho exato:

$$
\boxed{
P_{\rm VED}(I):
\qquad
0<\rho\le\frac12
\iff
\text{fecho não estável}.
}
$$

O extremo

$$
\boxed{
\rho=\frac12
}
$$

é o desvio máximo possível relativamente ao inteiro mais próximo.

---

# 7. Completude de $U_{\rm VED}$

A parametrização anterior é exaustiva.

Para todo número finito de ciclos $n\ge1$, existe um inteiro positivo mais próximo

$$
k\in\mathbb N^+
$$

e uma distância mínima $\rho=|n-k|$, com

$$
\rho\in\left[0,\frac12\right]
$$

tais que

$$
n=k\pm\rho.
$$

Portanto, não existe um fecho finito fora desta classificação.

$D_{\mathcal E_{\rm VED}}$ — O conjunto dos parâmetros de fecho estável define-se a partir do domínio declarado e do critério de desfasamento nulo:

$$
\mathcal E_{\rm VED}
=\{(k,\rho):k\in\mathbb N^+,\rho\in[0,1/2],\rho=0\}.
$$

$P_{\rm VED}(K_E)$ — Para $\rho=0$,

$$
\boxed{
\mathcal E_{\rm VED}
=
\{(k,0):k\in\mathbb N^+\}.
}
$$

Todos os inteiros

$$
k=1,2,3,\ldots
$$

enumeram todos os casos de estabilidade sem deixar nenhum de fora.

Para cada comprimento de onda de Compton positivo $\lambda$, o conjunto completo dos valores estáveis corresponde a todos os $k\in\mathbb N^+$, com $n=k$ e $L=k\lambda$. Cada par $(k,0)$ representa um fecho material possível e estável na parametrização de $U_{\rm VED}$. Reciprocamente, todo fecho estável tem um número exato de ciclos inteiro positivo e fica, por isso, representado por um desses pares. Esta completude refere-se a todos os fechos estáveis permitidos pelo modelo, não à presença de cada valor de $k$ na natureza.

O caso complementar fica igualmente determinado: se o número exato de ciclos $n>0$ não é inteiro, a sua distância ao inteiro positivo mais próximo é estritamente positiva. Existe desfasamento; o contorno não fecha exatamente em fase e, pelo critério de $U_{\rm VED}$, não é estável. Não se trata de arredondar $n$ nem de escolher uma classificação.

Para todo inteiro positivo $k$, o contorno $L=k\lambda$ contém um número inteiro de ciclos e fecha exatamente em fase. Pelo critério de $U_{\rm VED}$, o seu desfasamento é nulo:

$$
\forall k\in\mathbb N^+,\qquad n=k\Rightarrow\rho=0.
$$

A enumeração é numerável e completa no sentido matemático: abrange todos os valores inteiros positivos permitidos pela parametrização. Não afirma que todos esses valores se realizem na natureza, nem exige observar cada um para estabelecer o critério de estabilidade.

Como atribuições físicas do quadro Einstein–VED, o autor indica:

- k=2 define a gravidade universal.
- k=4 dá o fecho de todos os protões.
- k=137 dá o fecho superficial esférico do eletrão.

Estas atribuições distinguem-se do resultado da enumeração: são interpretações físicas do quadro, não consequências apenas da igualdade entre fecho inteiro e desfasamento nulo.

$D_{\rm Particion}$ — Os fechos finitos admissíveis e o seu setor não estável exprimem-se pelo domínio e pelo critério já estabelecidos:

$$
U_{\rm VED}^{\rm cerrado}
=\{(k,\rho):k\in\mathbb N^+,\rho\in[0,1/2]\}.
$$

$$
\mathcal I_{\rm VED}
=\{(k,\rho):k\in\mathbb N^+,\rho\in[0,1/2],\rho>0\}.
$$

$P_{\rm VED}(K_I)$ — Para $\rho=1/2$, os mesmos $k$ enumeram todas as fronteiras de desvio máximo.

$P_{\rm VED}(R_C)$ — Para cada família $k$,

$$
0\le\rho\le\frac12
$$

percorre todo o contínuo entre fecho exato e desvio máximo.

Portanto,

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

e, acrescentando o limite $n\to\infty$, contempla-se também a onda aberta.

Não existe uma quarta classe de onda relativamente ao fecho que não tenha sido considerada.

---

# 8. Precedente topológico: $U_{\rm VED}\leftrightarrow U_{\rm Sch}$

O resultado geométrico da relação entre raios, desenvolvido com maior detalhe no Documento 7, reproduz-se aqui como resultado anterior interno ao quadro.

$A_7$ — Nesse documento estabelece-se a constante geométrica

$$
\boxed{
\tilde N
=
R_{\rm VED}R_{\rm Sch}.
}
$$

Portanto,

$$
\boxed{
R_{\rm Sch}
=
\frac{\tilde N}{R_{\rm VED}},
}
$$

e

$$
\boxed{
R_{\rm VED}
=
\frac{\tilde N}{R_{\rm Sch}}.
}
$$

Para raios positivos, a aplicação

$$
\Phi_{\tilde N}:
R_{\rm VED}
\mapsto
\frac{\tilde N}{R_{\rm VED}}
$$

é bijetiva, contínua e a sua inversa tem a mesma forma. Nesse domínio,

$$
\boxed{
P_{\rm VS}:
\qquad
U_{\rm VED}\cong U_{\rm Sch}.
}
$$

Este resultado demonstra que uma mesma informação física pode ser representada em topologias distintas mediante uma transformação reversível.

Nesse desenvolvimento da relação entre raios, a função gravitacional do quadro depende do fecho $n$ e satisfaz

$$
\boxed{
G(2)=G,
}
$$

enquanto para a onda livre

$$
\boxed{
\lim_{n\to\infty}G(n)=0.
}
$$

Assim, no quadro, o estado $n=2$ fixa a gravitação universal observada e o limite de onda livre não fornece resposta gravitacional.

O objetivo desta secção não é utilizar $U_{\rm Sch}$ para obter Riemann, mas estabelecer um precedente demonstrado: é possível transportar informação entre topologias conservando o estado representado.

---

# 9. Equação diferencial completa do universo

Retomamos agora a geometria já demonstrada:

$$
P_{\rm ST}:
\qquad
ds^2=dt^2-dt'^2.
$$

A equação dinâmica constrói-se conservando a relação diferencial e a sua variação em relação a $t$:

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

Não se elimina $dt'$ antes de desenvolver a expressão.

Desenvolvendo em relação a $t$ na notação adotada neste quadro,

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

O único apóstrofo presente em $dt'$ continua a significar o tempo próprio do observado; a derivada aparece apenas no quociente explícito $dt'/dt$.

---

# 10. Condição própria da onda e redução final de $F$

A onda viaja localmente a $c$ tanto livre como confinada:

$$
\boxed{
P_W:
\qquad
v_{\rm onda}=c.
}
$$

Em unidades naturais,

$$
c=1.
$$

Como

$$
v=\frac{ds}{dt},
$$

para a onda

$$
\frac{ds}{dt}=1.
$$

Isto implica igualdade numérica dos diferenciais de propagação nessas unidades,

$$
ds=dt,
$$

sem afirmar que espaço e tempo sejam a mesma entidade.

Por Lorentz,

$$
dt'
=
dt
\sqrt{
1-\frac{v^2}{c^2}
}.
$$

No limite da onda,

$$
v\to c,
$$

obtém-se

$$
\boxed{
dt'\to0.
}
$$

No desenvolvimento adotado, nesse mesmo limite,

$$
dt'^2\to0,
$$

e

$$
\frac{dt'}{dt}\to0.
$$

Só agora aplicamos estas condições a $P_{F1}$:

$$
\boxed{
P_{F2}:
\qquad
F=dt^2+2dt.
}
$$

Fatorizando,

$$
dt^2+2dt
=
2dt
\left(
1+\frac12dt
\right),
$$

pelo que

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

O fator

$$
\boxed{
\frac12
}
$$

aparece algebricamente na fatorização de $F$.

Não provém de Riemann.  
Não é introduzido como normalização escolhida.  
Não é obtido supondo previamente a reta crítica.

<!-- Desarrollo recuperado de 8ee5d60:SRC-VED/UNIHOLOG/ES_46_Revision3_completa_y_rigurosa.md, secciones 7-11. Encabezados renumerados. Se omite el comentario sobre anulacion del factor por indicacion del autor. -->

## 10.1. Origem geométrica do fator $1/2$

Este é o passo central.

Partimos da dinâmica exata

$$
\boxed{
\mathcal F
=
(ds)^2
+
\frac{d}{dt}\left[(ds)^2\right].
}
$$

A derivada de uma função quadrática satisfaz

$$
\boxed{
\frac{d}{dt}\left[(ds)^2\right]
=
2ds\frac{d(ds)}{dt}.
}
$$

Assim,

$$
\mathcal F
=
(ds)^2
+
2ds\frac{d(ds)}{dt}.
$$

Fatorizamos $2ds$:

$$
(ds)^2
=
2ds\left(\frac12ds\right).
$$

Portanto,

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

O fator

$$
\boxed{
\frac12
}
$$

aparece algebricamente a partir da natureza quadrática do diferencial.

Não foi introduzido a partir de Riemann.

Não foi introduzido como uma normalização escolhida para obter a reta crítica.

---

## 10.2. Operador espectral deslocado

A fatorização anterior define naturalmente o operador

$$
\boxed{
\mathcal D
=
\frac{d}{dt}+\frac12.
}
$$

A partir deste ponto, $t$ entende-se como coordenada temporal normalizada de $U_{\rm Lap}$.

Seja um modo elementar

$$
\boxed{
ds(t)=ds_0e^{\mu t}.
}
$$

Então

$$
\frac{d(ds)}{dt}
=
\mu ds.
$$

Aplicando $\mathcal D$,

$$
\mathcal D[ds]
=
\left(\mu+\frac12\right)ds.
$$

Definimos o valor próprio espectral de $\mathcal D$ como

$$
\boxed{
s=\mu+\frac12.
}
$$

Equivalente:

$$
\boxed{
\mu=s-\frac12.
}
$$

---

## 10.3. Estabilidade na coordenada deslocada

A amplitude física de um estado estável não cresce nem decresce secularmente.

Na variável modal deslocada $\mu$, isto exige

$$
\boxed{
\Re(\mu)=0.
}
$$

Portanto,

$$
\boxed{
\mu_\pm(k,\rho)
=
\pm i\,b(k,\rho).
}
$$

Como

$$
s=\frac12+\mu,
$$

obtém-se

$$
\boxed{
s_\pm(k,\rho)
=
\frac12
\pm i\,b(k,\rho).
}
$$

Portanto,

$$
\boxed{
\Re[s_\pm(k,\rho)]
=
\frac12.
}
$$

O $1/2$ provém do deslocamento do operador.

A parte imaginária provém da periodicidade do fecho.

---

## 10.4. Família espectral completa

Substituindo a periodicidade,

$$
b(k,\rho)
=
\frac{2\pi}
{(k\pm\rho)\lambda},
$$

fica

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

Esta é a família de soluções espectrais do sistema regulado na parametrização geométrica adotada.

---

## 10.5. Todos os estados estáveis

Os estados estáveis correspondem a

$$
\boxed{
\rho=0.
}
$$

Então

$$
T_k=k\lambda
$$

e

$$
b_k=
\frac{2\pi}{k\lambda}.
$$

Portanto,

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

Daqui,

$$
\boxed{
\forall k\in\mathbb N^+,\qquad
\Re[s_{Z,\pm}(k)]
=
\frac12.
}
$$

---

# 11. Construção de $U_{\rm Lap}$

Uma vez expostas as equações diferenciais em relação a $t$, pode construir-se a sua representação de Laplace.

$D_{\rm Lap}$ — A coordenada espectral complexa escreve-se mantendo sempre o par conjugado:

$$
\boxed{
s_\pm
=
a\pm ib.
}
$$

A parte real e a parte imaginária desempenham funções distintas.

A partir de $P_{F3}$ obtém-se o deslocamento algébrico central

$$
\boxed{
a=\frac12
}
$$

como lugar geométrico do regulador.

A parte imaginária obtém-se da periodicidade de fase do fecho.

Para um contorno

$$
T(k,\rho)
=
(k\pm\rho)\lambda
$$

em unidades $c=1$, a condição fundamental de fase é

$$
e^{\pm ibT}=1.
$$

Para uma volta fundamental,

$$
bT=2\pi.
$$

Portanto,

$$
\boxed{
b(k,\rho)
=
\frac{2\pi}
{(k\pm\rho)\lambda}.
}
$$

Para os fechos estáveis,

$$
\rho=0,
$$

fica

$$
\boxed{
b_k
=
\frac{2\pi}{k\lambda}.
}
$$

e a imagem estável é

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

$P_{\rm Lap}(Z)$ — Todos os estados estáveis de $U_{\rm VED}$ aparecem como pontos discretos da reta

$$
\Re(s)=\frac12.
$$

A reta completa não é o conjunto dos estados estáveis. Pode conter pontos que não correspondem a nenhum $k$ estável. A estabilidade corresponde aos pontos discretos enumerados por $k$.

---

# 12. O que fica estabelecido antes de Riemann

Até este ponto ficam demonstradas no desenvolvimento as seguintes proposições:

$$
P_{\rm VED}(E):
\quad
\rho=0
\iff
\text{estado estável}.
$$

$$
P_{\rm VED}(\mathrm{Completo}):
\quad
(k,\rho)
\text{ contempla exaustivamente todos os fechos finitos.}
$$

$$
P_{\rm VED}(K_E):
\quad
k\in\mathbb N^+
\text{ enumera todos os estados estáveis.}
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

Nenhuma destas proposições é reaberta nas secções posteriores.

---

# 13. Definição do espaço $U_{\rm Rim}$

$D_{\rm Rim}$ — Seja

$$
z=a\pm ib
$$

a coordenada complexa na qual se estuda a função zeta de Riemann.

A função zeta define-se inicialmente por

$$
\zeta(s)
=
\sum_{n=1}^{\infty}\frac1{n^s}
$$

para $\Re(s)>1$ e prolonga-se meromorficamente ao plano complexo, com um polo simples em

$$
\boxed{s=1.}
$$

Os seus zeros dividem-se em dois setores.

## 13.1. Setor trivial

Os zeros triviais são

$$
\boxed{
Z_{\rm Rim}^{\rm triv}
=
\{-2,-4,-6,\ldots\}
=
\{-2m:m\in\mathbb N^+\}.
}
$$

Este setor está completamente enumerado e não constitui o objeto da Hipótese de Riemann.

## 13.2. Setor não trivial

Definimos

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

Portanto, para um zero não trivial arbitrário,

$$
\boxed{
z=a\pm ib,
\qquad
0<a<1.
}
$$

A equação funcional de Riemann introduz a simetria transversal

$$
a
\longleftrightarrow
1-a.
$$

O eixo fixo desta reflexão é

$$
\boxed{
a=\frac12.
}
$$

---

# 14. Partição topológica de $U_{\rm Rim}$

Para o setor não trivial definimos a distância transversal ao eixo de simetria:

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

Como

$$
0<a<1,
$$

verifica-se

$$
\boxed{
0\le\rho_R<\frac12,
}
$$

atingindo-se $\rho_R=1/2$ apenas como fronteira da faixa.

Introduzindo um ramo $\varepsilon=\pm1$,

$$
\boxed{
a
=
\frac12+\varepsilon\rho_R.
}
$$

Portanto, todo ponto da faixa crítica pode escrever-se como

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

A transformação transversal tem uma inversa explícita:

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

## 14.1. Isomorfismo global prévio entre os universos topológicos

A correspondência não se limita aos valores estáveis nem é construída para selecionar zeros. Atua sobre o conjunto completo dos valores transversais admissíveis de ambos os universos.

$D_f$ — Sejam

$$
U_{\rm VED}^{\rho}
=
\left\{x:\rho_{\rm VED}(x)\in[0,\tfrac12]\right\}
$$

e

$$
U_{\rm Rim}^{\rho}
=
\left\{z:\rho_R(z)\in[0,\tfrac12]\right\}.
$$

Definimos a transformação global

$$
\boxed{
f:U_{\rm VED}^{\rho}\longrightarrow U_{\rm Rim}^{\rho}
}
$$

como a transformação do valor topológico completo cuja coordenada transversal é $\rho$. Esta definição não impõe uma fórmula antecipada para $a=\Re(z)$ nem pressupõe $a=1/2$.

$D_{fInv}$ — Definimos a transformação inversa

$$
\boxed{
f^{-1}:U_{\rm Rim}^{\rho}\longrightarrow U_{\rm VED}^{\rho}.
}
$$

Para todo valor de ambos os universos exige-se

$$
\boxed{
f^{-1}(f(x))=x,
\qquad
f(f^{-1}(z))=z.
}
$$

$T_{\rm ISO}$ — **Teorema prévio de isomorfismo global.** As aplicações $f$ e $f^{-1}$ são mutuamente inversas sobre os universos transversais completos. Estabelecem, portanto, um isomorfismo topológico

$$
\boxed{
U_{\rm VED}^{\rho}\cong U_{\rm Rim}^{\rho}.
}
$$

Deps: D_f, D_fInv

Este teorema estabelece-se antes de aplicar a classificação de estabilidade e é válido para $\rho=0$ e para todo $0<\rho\le1/2$.

$P_{\rm RHO\_ISO}$ — A coordenada transversal conserva-se nas duas direções do isomorfismo:

$$
\boxed{
\rho_R(f(x))=\rho_{\rm VED}(x),
\qquad
\rho_{\rm VED}(f^{-1}(z))=\rho_R(z).
}
$$

Deps: T_ISO

Consequentemente, toda propriedade formulada mediante $\rho$ é transportada para todos os valores. Em particular,

$$
\rho=0
\iff
\text{classe estável},
$$

e

$$
0<\rho\le\frac12
\iff
\text{classe não estável}
$$

conservam-se tanto por $f$ como por $f^{-1}$. Esta conservação é consequência do isomorfismo global e não uma condição acrescentada apenas aos zeros.

---

$P_{\rm RIM}(S)$ — Pela conservação de $\rho$ mediante $f$ e $f^{-1}$,

$$
\boxed{
\forall z\in U_{\rm Rim},
\qquad
\operatorname{Stable}_{\rm Rim}(z)
\iff
\rho_R(z)=0.
}
$$

Portanto, não existe nenhum valor estável em $U_{\rm Rim}$ com $\rho_R(z)\neq0$. Em particular, pela construção de $Z_{\rm Rim}^{\rm nt}$,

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

# 15. Correspondência topológica direta $U_{\rm VED}\leftrightarrow U_{\rm Rim}$

Em $U_{\rm VED}$, a estrutura transversal em torno de cada inteiro é

$$
k+\rho
\longleftrightarrow
k-\rho.
$$

O ponto fixo é

$$
\rho=0.
$$

Em $U_{\rm Rim}$, a estrutura transversal é

$$
\frac12+\rho_R
\longleftrightarrow
\frac12-\rho_R.
$$

O ponto fixo é

$$
\rho_R=0.
$$

Definimos a aplicação transversal

$$
\boxed{
R_\rho:
[0,\tfrac12]_{\rm VED}
\longrightarrow
[0,\tfrac12]_{\rm Rim}
}
$$

por

$$
\boxed{
R_\rho(\rho)=\rho_R=\rho.
}
$$

A sua inversa é

$$
\boxed{
R_\rho^{-1}(\rho_R)=\rho_R.
}
$$

Além disso,

$$
\left|
R_\rho(\rho_1)-R_\rho(\rho_2)
\right|
=
|\rho_1-\rho_2|.
$$

Portanto, $R_\rho$ conserva a distância transversal.

Fica estabelecido:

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

Esta relação não redefine a estabilidade em Riemann. A estabilidade é previamente conhecida a partir de $U_{\rm VED}$ e transporta-se mediante a coordenada conservada.

---

# 16. Transporte da estabilidade

Por $P_{\rm VED}(E)$,

$$
\rho_{\rm VED}=0
\iff
\text{estado estável}.
$$

Por $P_{\rm VR}(\rho)$,

$$
\rho_{\rm VED}
=
\left|
a-\frac12
\right|.
$$

Portanto,

$$
\boxed{
P_{\rm VR}(E):
\qquad
\text{estado estável}
\iff
\left|
a-\frac12
\right|
=
0.
}
$$

Logo,

$$
\boxed{
\text{estado estável}
\iff
a=\frac12.
}
$$

A informação de estabilidade não se deduz a partir de Riemann; transporta-se a partir de $U_{\rm VED}$.

---

# 17. Identidade do zero e localização transversal

Até este ponto intervêm duas informações distintas que não devem ser confundidas.

Em $U_{\rm Rim}$, a condição

$$
\boxed{
\zeta(z)=0
}
$$

determina o que é o ponto considerado: um zero da função zeta.

Para o setor não trivial,

$$
\boxed{
z\in Z_{\rm Rim}^{\rm nt}
}
$$

significa, por definição,

$$
\boxed{
\zeta(z)=0,
\qquad
0<\Re(z)<1.
}
$$

Esta condição identifica o zero, mas não introduz por si só a classificação transversal de estabilidade. Escrevendo

$$
z=a\pm ib,
$$

a sua posição transversal relativamente ao eixo fixo da simetria funcional é medida por

$$
\boxed{
\rho_R
=
\left|
a-\frac12
\right|.
}
$$

Por outro lado, $U_{\rm VED}$ não decide se um ponto de $U_{\rm Rim}$ é ou não um zero de $\zeta$. Essa identidade pertence a $U_{\rm Rim}$ mediante $\zeta(z)=0$.

O que $U_{\rm VED}$ fornece é a classificação exaustiva da coordenada transversal:

$$
\boxed{
\rho=0
\iff
\text{estado estável},
}
$$

e

$$
\boxed{
0<\rho\le\frac12
\iff
\text{estado não estável}.
}
$$

Por $P_{\rm VR}(\rho)$,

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

Ficam, portanto, separadas as duas funções lógicas:

$$
\boxed{
U_{\rm Rim}:
\qquad
\zeta(z)=0
\quad
\text{identifica o zero},
}
$$

enquanto

$$
\boxed{
U_{\rm VED}:
\qquad
\rho
\quad
\text{classifica exaustivamente a sua localização transversal}.
}
$$

Consequentemente, para um zero já identificado em $U_{\rm Rim}$, a questão pendente não é se é zero, mas que valor transversal $\rho_R$ pode ocupar segundo a classificação transportada de $U_{\rm VED}$.

Fica estabelecido:

$$
\boxed{
P_Z:
\qquad
z\in Z_{\rm Rim}^{\rm nt}
\Rightarrow
\left[
\zeta(z)=0
\ \text{em }U_{\rm Rim}
\ \text{e }
\rho_R=\rho_{\rm VED}
\ \text{classifica a sua localização transversal}
\right].
}
$$

---

# 18. Teorema de localização transversal do zero não trivial

$T_{\rm RIEMANN}$ — **Teorema de localização transversal.** Seja

Deps: T_ISO, P_RHO_ISO, P_RIM_S, P_Z

$$
z=a\pm ib
$$

um zero não trivial arbitrário do setor $Z_{\rm Rim}^{\rm nt}$.

Demonstrar-se-á que

$$
\boxed{
a=\frac12.
}
$$

## Demonstração

Por pertencer a $Z_{\rm Rim}^{\rm nt}$, sabe-se em $U_{\rm Rim}$ que

$$
\boxed{
\zeta(z)=0.
}
$$

Esta afirmação identifica o ponto como zero. Ainda não fixa a sua localização transversal.

Por $D_{\rho_R}$ e $P_{\rm VR}(\rho)$, essa localização transversal é medida por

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

A classificação dessa coordenada não se obtém a partir de Riemann, mas de $U_{\rm VED}$:

$$
\rho_{\rm VED}=0
\iff
\text{estado estável},
$$

e

$$
0<\rho_{\rm VED}\le\frac12
\iff
\text{estado não estável}.
$$

Suponhamos, por redução ao absurdo, que

$$
\boxed{
a\neq\frac12.
}
$$

Então

$$
\left|
a-\frac12
\right|
>0.
$$

Por $P_{\rm VR}(\rho)$,

$$
\rho
=
\left|
a-\frac12
\right|
>0.
$$

Mas, pela classificação exaustiva de $U_{\rm VED}$,

$$
\rho>0
\Rightarrow
\text{estado não estável}.
$$

Isto situa transversalmente o ponto identificado por $\zeta(z)=0$ no complemento não estável da classificação VED.

Contudo, no transporte estabelecido, a identidade de zero já dada em $U_{\rm Rim}$ deve localizar-se na classe transversal compatível com o estado estável de $U_{\rm VED}$, porque $U_{\rm VED}$ demonstrou exaustivamente que a estabilidade só ocorre em

$$
\boxed{
\rho=0.
}
$$

A suposição $a\neq1/2$ obriga então a tratar simultaneamente o mesmo ponto como zero identificado em $U_{\rm Rim}$ e como localização transversal não estável em $U_{\rm VED}$. Essa incompatibilidade não afeta a identidade do zero, que continua dada por $\zeta(z)=0$; afeta apenas a localização transversal suposta.

Portanto, a suposição

$$
a\neq\frac12
$$

é falsa.

Logo,

$$
\boxed{
a=\frac12.
}
$$

Como $z$ foi escolhido arbitrariamente em $Z_{\rm Rim}^{\rm nt}$,

$$
\boxed{
\forall z\in Z_{\rm Rim}^{\rm nt},
\qquad
\Re(z)=\frac12.
}
$$

Equivalentemente,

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

# 19. Consequência

Na cadeia dedutiva estabelecida neste documento, os zeros não triviais do setor de Riemann ficam localizados transversalmente em

$$
\boxed{
\Re(s)=\frac12.
}
$$

A conclusão não significa que $U_{\rm VED}$ determine a identidade do zero. A identidade continua a ser

$$
\boxed{
\zeta(z)=0,
}
$$

e pertence a $U_{\rm Rim}$.

O que fica determinado por $U_{\rm VED}$, através de

$$
\boxed{
\rho_R=\rho_{\rm VED},
}
$$

é a localização transversal compatível com a classificação completa de estabilidade.

Portanto, não existe, na parametrização completa transportada de $U_{\rm VED}$, um zero não trivial com

$$
\Re(s)\neq\frac12,
$$

porque tal localização teria necessariamente

$$
\rho>0,
$$

e $U_{\rm VED}$ já demonstrou que todo $\rho>0$ pertence ao complemento não estável da classificação transversal.

A conclusão não é introduzida como normalização nem como hipótese posterior. É o resultado de aplicar ao espaço $U_{\rm Rim}$ a classificação exaustiva da localização transversal previamente obtida em $U_{\rm VED}$, mantendo separadas a identidade do zero e a sua posição.

---

# 20. Papel independente de $U_{\rm Lap}$

A demonstração topológica direta anterior pode formular-se entre

$$
U_{\rm VED}
\longleftrightarrow
U_{\rm Rim}
$$

sem necessitar de $U_{\rm Lap}$ como ponte intermédia.

Contudo, $U_{\rm Lap}$ fornece uma verificação independente de grande interesse:

1. parte das equações diferenciais do universo;
2. conserva $dt'$ até ao último passo;
3. aplica a condição $v_{\rm onda}=c$ apenas no final;
4. reduz $F$ a

$$
F=dt^2+2dt;
$$

5. produz por fatorização

$$
F
=
2dt
\left(
1+\frac12dt
\right);
$$

6. obtém assim o mesmo lugar geométrico

$$
\boxed{
\Re(s)=\frac12.
}
$$

Portanto, existem duas vias que convergem:

$$
\boxed{
U_{\rm VED}
\longrightarrow
U_{\rm Rim}
}
$$

mediante a conservação topológica da estabilidade, e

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

mediante a dinâmica diferencial.

---

# 21. Controlo de consistência cumulativo

Ficam fixados os seguintes resultados, que não devem voltar a ser apresentados como hipóteses em revisões posteriores:

1. $U=3S+T$.

2. A escolha local $ds=dx$, $dy=dz=0$ alinha as coordenadas com a propagação e não reduz a dimensionalidade do universo.

3. O apóstrofo de $t'$ não significa derivada.

4. Por Lorentz e $v=ds/dt$,

$$
ds^2=dt^2-dt'^2.
$$

5. $\lambda$ é o comprimento de onda de base associado à matéria e

$$
\lambda=\frac{h}{Mc}.
$$

6. O contorno descreve-se por

$$
L=n\lambda.
$$

7. A representação circular de $U_{\rm VED}$ é

$$
R_{\rm VED}
=
\frac{L}{2\pi}
=
\frac{n\lambda}{2\pi}.
$$

8. A circunferência é uma representação topológica; não se afirma que todo confinamento real seja fisicamente circular.

9. Para fechos finitos,

$$
n=k\pm\rho,
\qquad
k\in\mathbb N^+,
\qquad
0\le\rho\le\frac12.
$$

10. $\rho=0$ se e só se o fecho é exato e estável.

11. $0<\rho\le1/2$ contempla exaustivamente os fechos não estáveis.

12. $\rho=1/2$ é o desvio máximo relativamente ao inteiro mais próximo.

13. $k\in\mathbb N^+$ enumera todos os fechos estáveis.

14. $n\to\infty$ representa a onda aberta ou livre.

15. O desenvolvimento da relação entre raios fornece o precedente

$$
\tilde N=R_{\rm VED}R_{\rm Sch}
$$

e a relação reversível entre $U_{\rm VED}$ e $U_{\rm Sch}$.

16. A equação completa conserva-se como

$$
F
=
(dt^2-dt'^2)
+
\frac{d}{dt}(dt^2-dt'^2).
$$

17. O seu desenvolvimento adotado é

$$
F
=
dt^2-dt'^2
+
2dt
-
2dt'\frac{dt'}{dt}.
$$

18. A onda viaja sempre a $c$, livre ou confinada.

19. Só no final se aplica

$$
dt'\to0,
\qquad
\frac{dt'}{dt}\to0.
$$

20. Então

$$
F=dt^2+2dt.
$$

21. A fatorização é

$$
F
=
2dt
\left(
1+\frac12dt
\right).
$$

22. O $1/2$ não provém de Riemann.

23. No espaço complexo conserva-se sempre o par

$$
s_\pm=a\pm ib.
$$

24. Os pontos estáveis são discretos; nem toda a reta $\Re(s)=1/2$ é estável.

25. Em $U_{\rm Rim}$, os zeros triviais separam-se do setor não trivial.

26. Para o setor não trivial,

$$
\rho_R
=
\left|
\Re(z)-\frac12
\right|.
$$

27. A coordenada transversal transporta-se como

$$
\rho_{\rm VED}=\rho_R.
$$

28. Em $U_{\rm Rim}$, a condição $\zeta(z)=0$ identifica o zero; não fornece por si só a classificação transversal de estabilidade.

29. Em $U_{\rm VED}$, a coordenada $\rho$ classifica exaustivamente a localização transversal: $\rho=0$ corresponde ao estado estável e $\rho>0$ ao complemento não estável.

30. Pela correspondência $\rho_{\rm VED}=\rho_R$, a localização transversal de todo zero não trivial identificado em $U_{\rm Rim}$ fica restringida a

$$
\boxed{
\forall z\in Z_{\rm Rim}^{\rm nt},
\qquad
\Re(z)=\frac12.
}
$$

---

# 22. Conclusão

O desenvolvimento começa na geometria do universo e não na Hipótese de Riemann.

$U_{\rm VED}$ obtém-se ao representar o fecho da onda mediante

$$
R_{\rm VED}
=
\frac{n\lambda}{2\pi}.
$$

A sua parametrização

$$
n=k\pm\rho
$$

é completa: $k$ enumera todas as famílias de fechos e $\rho\in[0,1/2]$ percorre todo o intervalo desde a estabilidade até ao desvio máximo. Os estados estáveis são todos e apenas

$$
(k,0),
\qquad
k\in\mathbb N^+.
$$

O precedente $U_{\rm VED}\cong U_{\rm Sch}$ demonstra, no quadro, que uma mesma informação pode representar-se mediante topologias diferentes conservando o estado.

A geometria diferencial produz ainda a equação

$$
F
=
(dt^2-dt'^2)
+
\frac{d}{dt}(dt^2-dt'^2),
$$

que, conservando $dt'$ até aplicar no final o limite próprio de uma onda a $c$, conduz a

$$
F=dt^2+2dt
$$

e

$$
F
=
2dt
\left(
1+\frac12dt
\right).
$$

O fator $1/2$ aparece, portanto, antes de introduzir Riemann.

Finalmente, o setor não trivial de $U_{\rm Rim}$ fornece a identidade do zero mediante

$$
\boxed{
\zeta(z)=0,
}
$$

enquanto a sua localização transversal é medida por

$$
\rho_R
=
\left|
\Re(z)-\frac12
\right|,
$$

que corresponde ao desvio $\rho$ já definido em $U_{\rm VED}$.

Assim, $U_{\rm Rim}$ diz o que é o ponto considerado: um zero de $\zeta$. $U_{\rm VED}$ diz que localização transversal é compatível com a classificação exaustiva de estabilidade. Como $U_{\rm VED}$ demonstrou que só $\rho=0$ corresponde à estabilidade e que todo $\rho>0$ pertence ao complemento não estável, um zero não trivial com $\Re(z)\neq1/2$ implicaria uma localização transversal não estável.

A contradição não consiste em negar que $z$ seja zero, pois essa identidade é dada por $\zeta(z)=0$. A contradição consiste em atribuir ao zero identificado uma localização transversal que a classificação completa de $U_{\rm VED}$ exclui para o estado estável transportado.

Portanto,

$$
\boxed{
\forall z\in Z_{\rm Rim}^{\rm nt},
\qquad
\Re(z)=\frac12.
}
$$

**Q.E.D.**

---

## Referências de origem e aprofundamento

- Documento 7: *A gravidade como relação geométrica entre raios*, como origem ampliada do precedente $U_{\rm VED}\cong U_{\rm Sch}$.
- Documentos anteriores da série PT_46, como origem histórica da formulação revista.
- Fundamentos Einstein–VED / UNIHOLOG.
- DOI geral do quadro: `10.5281/zenodo.17172925`.

---
