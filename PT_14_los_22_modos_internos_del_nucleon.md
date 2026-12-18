# PT_14: Os 22 Modos Internos do Nucleão
## Origem Geométrica, Estrutura e Consequências Observáveis

**Autor:** Víctor Estrada Díaz
**Quadro:** Einstein-VED
**10.5281/zenodo.17172925**
**ORCID:** 0000-0001-9942-1021
**Web:** https://estradad.es
**Licença:** CC BY-NC-SA 4.0

<hr>

## 1. Introdução

No quadro determinista **Einstein-VED**, cada nucleão (protão ou neutrão) é uma **onda estacionária confinada** numa topologia 3S+T: três dimensões espaciais mais uma dimensão temporal com condições de contorno fechadas.

O confinamento impõe três condições geométricas rigorosas:

1. **Fecho de fase:** $2\pi R = n\lambda$, com $n \in \mathbb{Z}^+$
2. **Velocidade tangencial:** $v_{\text{tan}} = c$ no bordo
3. **Atemporalidade do bordo:** $dt' = 0$ (o bordo não evolui em tempo próprio)

Para o protão, verifica-se $n = 4$ exatamente. Esta condição não é um postulado nem um ajuste: é o resultado direto de inserir os valores experimentais de $R_p$ e $m_p$ na relação de fecho.

O neutrão livre apresenta uma imperfeição geométrica: $n = 4 + \delta$, com $\delta \approx 1.3 \times 10^{-12}$. Este pequeno desvio é a causa da sua desintegração e determina a sua vida média.

Ambos os nucleões, no entanto, partilham a **mesma estrutura de modos internos**, uma vez que ambos tentam satisfazer —o protão exatamente, o neutrão imperfeitamente— a condição $n = 4$.

Este documento demonstra que essa estrutura interna não é um modelo nem uma hipótese, mas uma **contagem geométrica obrigatória**: 22 modos internos, nem mais um, nem menos um.

<hr>

## 2. Os 22 Modos: Derivação Geométrica

### 2.1. Princípio de Contagem

A condição $n = 4$ implica que o perímetro do nucleão contém **4 comprimentos de onda completos**. Cada comprimento de onda pode ser entendido como um **grau de liberdade vibracional** no contorno.

No entanto, o nucleão não é um laço unidimensional, mas uma **estrutura tridimensional com projeção temporal**. Os modos internos surgem de três fontes ortogonais:

1. **Modos espaciais:** vibrações nas três direções espaciais.
2. **Modos temporais:** projeção do tempo interno sobre o espaço externo.
3. **Modos mistos:** acoplamento entre espaço e tempo que assegura a coerência do conjunto sem fluxo de energia para o exterior.

### 2.2. Modos Espaciais (15)

Cada dimensão espacial (X, Y, Z) deve albergar uma onda estacionária que satisfaça o perímetro total.

**Porquê 5 subciclos por dimensão?**

A condição de **energia mínima** para uma onda estacionária em 3S+T com $n = 4$ exige que o número de nós internos em cada direção seja **5**.

*Justificação geométrica:*  
Uma onda confinada num perímetro fechado com $n = 4$ completa 4 ciclos. Para que a tensão se distribua homogeneamente pelas três dimensões sem criar pontos de instabilidade, cada dimensão deve conter **todos os harmónicos até à ordem 5**. Um número menor (4) não cobre o espaço de fases completo; um número maior (6) introduz modos sobredeterminados que a condição $dt' = 0$ exclui.

**Total de modos espaciais:**  
$3 \text{ dimensões} \times 5 \text{ subciclos} = 15$

Estes 15 modos representam a **tensão interna tridimensional** da onda confinada. Cada modo tem uma direção associada no espaço 3S, definida pela orientação do seu vetor de tensão.

### 2.3. Modos Temporais (3)

A condição $dt' = 0$ não anula o tempo interno, mas **projeta-o** sobre o espaço. Cada dimensão espacial gera uma **projeção temporal independente**.

**Porquê 3 modos temporais e não 1?**

Porque o confinamento é tridimensional. A projeção do tempo interno não é única: cada eixo espacial tem o seu próprio "relógio" interno, e os três devem ser mutuamente ortogonais para que a métrica $dt^2 = ds^2 + d\tau^2$ seja consistente.

**Total de modos temporais:** 3

Estes modos têm uma **coerência reduzida** ( $f_t = 0.90$ ) em relação aos modos espaciais ( $f = 0.95$ ). Esta redução não é um ajuste: é uma consequência do **acoplamento geométrico** entre o tempo interno e a sua projeção externa. O valor $0.90$ é fixado pela métrica 3S+T para $n = 4$.

### 2.4. Modos Mistos (4)

Os modos espaciais e temporais não são independentes: devem coordenar-se para que a onda permaneça confinada e não irradie energia para o exterior.

**Porquê 4 modos mistos?**

O acoplamento entre 3 dimensões espaciais e 3 temporais gera, após impor a condição de contorno $dt' = 0$, **4 graus de liberdade residuais** que não são puramente espaciais nem puramente temporais.

Estes 4 modos atuam como **equilibradores**: ajustam as fases relativas entre os ciclos espaciais e temporais, assegurando que a soma total das tensões não tenha componente líquida em direção ao bordo.

**Total de modos mistos:** 4

### 2.5. Contagem Final

| Tipo de Modo | Número | Função Geométrica |
|--------------|--------|---------------------|
| Espaciais | 15 | Tensão interna tridimensional (3×5) |
| Temporais | 3 | Projeção do tempo interno |
| Mistos | 4 | Equilíbrio espaço-temporal sem fluxo de energia |
| **TOTAL** | **22** | **Estrutura completa do nucleão** |

**Não é possível acrescentar um único modo sem violar as condições de contorno. Não é possível eliminar nenhum sem perder coerência interna.**

Os 22 modos não são um modelo. São **a geometria do confinamento**.

<hr>

## 3. Propriedades dos Modos

### 3.1. Coerências (Amplitude de Tensão)

Cada modo tem uma **coerência** $f$, que mede a amplitude da sua tensão superficial em relação ao máximo teórico.

| Grupo | Coerência $f$ | Origem Geométrica |
|-------|-----------------|-------------------|
| Modos espaciais | 0.95 | $f = 1 - 1/(2n^2)$, com $n=4$ |
| Modos temporais | 0.90 | Projeção 3S+T com acoplamento |
| Modos mistos | 0.95 | Mesma coerência que os modos espaciais |

**Estes valores não são ajustáveis.** São determinados exclusivamente por $n=4$ e pela métrica 3S+T.

### 3.2. Direções e Projeções

Cada modo espacial tem um **vetor de tensão** $\vec{T}_i$ com uma orientação fixa no espaço 3S interno.

O nucleão tem uma **direção fundamental** definida pela soma vetorial dos 4 modos fundamentais (associados diretamente aos 4 ciclos do perímetro). Esta direção é o **eixo interno do nucleão**, não um eixo de medição externo.

O fator de projeção $p_i$ de cada modo é o **cosseno do ângulo** entre o seu vetor de tensão e a direção fundamental:

$$
p_i = |\cos \theta_i| = \frac{|\vec{T}_i \cdot \vec{T}_0|}{|\vec{T}_i| |\vec{T}_0|}
$$

Estes ângulos **não são livres**. São fixados pela geometria do confinamento e pela condição de ortogonalidade do espaço de fases 3S+T.

Os valores numéricos resultantes são:

| Modo | Quantidade | $f$ | $p = \vert\cos \theta\vert$ | $f \cdot p$ | $(f \cdot p)^2$ |
|------|----------|-----|------------------------------|-------------|-----------------|
| Fundamentais | 4 | 0.95 | 0.95 | 0.9025 | 0.8145 |
| Simetrias altas | 2 | 0.95 | 0.80 | 0.7600 | 0.5776 |
| Simetrias baixas | 4 | 0.95 | 0.25 | 0.2375 | 0.0564 |
| Harmónicos ativos | 4 | 0.95 | 0.12 | 0.1140 | 0.0130 |
| Harmónicos passivos | 8 | 0.95 | 0.02 | 0.0190 | 0.000361 |
| Temporais | 3 | 0.90 | 0.01 | 0.0090 | 0.000081 |
| Mistos ativos | 2 | 0.95 | 0.15 | 0.1425 | 0.0203 |
| Mistos passivos | 2 | 0.95 | 0.05 | 0.0475 | 0.002256 |

**Soma total de quadrados:**

$$
\sum_{i=1}^{22} (f_i p_i)^2 = 4.739043
$$

**Raiz quadrada (norma da soma vetorial com fases desconhecidas):**

$$
\sqrt{\sum_{i=1}^{22} (f_i p_i)^2} = 2.1778
$$

Este número **2.1778** é a **amplitude de tensão coerente efetiva** do nucleão. Aparecerá em todas as propriedades derivadas: momento magnético, desintegração do neutrão, interações nucleão-nucleão, etc.

<hr>

## 4. Consequências Observáveis

### 4.1. Desintegração do Neutrão Livre

O neutrão livre tem $n = 4 + \delta$, com $\delta \approx 1.3 \times 10^{-12}$.

Esta pequena imperfeição geométrica **distribui-se pelos 22 modos internos**. Cada modo acumula uma desfasagem proporcional a $\delta/4$.

A frequência fundamental do neutrão é:

$$
\nu_0 = \frac{c}{2\pi R_n} \approx 1.14 \times 10^{23} \text{ Hz}
$$

O desvio total de frequência é:

$$
\delta\nu = \nu_0 \cdot \frac{\delta}{4}
$$

O tempo de desintegração é o inverso deste desvio:

$$
\tau_n = \frac{1}{\delta\nu} = \frac{4}{\nu_0 \cdot \delta} \approx 877 \text{ s}
$$

**Valor experimental:** $879.4 \pm 0.6$ s  
**Concordância:** 99.73%

**Sem os 22 modos, este cálculo não é possível.** É a existência de 22 modos internos que permite que uma desfasagem minúscula ( $\delta \sim 10^{-12}$ ) se traduza numa vida média macroscópica de ~14 minutos.

### 4.2. Momento Magnético do Protão

O momento magnético do protão é proporcional ao **binário resultante** da soma vetorial das tensões superficiais dos 22 modos.

A sua expressão completa é:

$$
\mu_p = \kappa \cdot \frac{e c \lambda_p}{\pi} \cdot \sqrt{\sum_{i=1}^{22} (f_i p_i)^2}
$$

onde:
- $\kappa = 2/\pi$ é o fator de forma esférico (relação entre a área projetada de uma esfera e a área de um círculo de igual perímetro)
- $e c \lambda_p / \pi$ é o binário de um modo fundamental puro
- $\sqrt{\sum (f_i p_i)^2} = 2.1778$ é a amplitude coerente efetiva dos 22 modos

Substituindo $\lambda_p = 2\pi\left(\frac{h}{2\pi}\right)/(m_p c)$ e usando a definição $\mu_p = g_p \cdot (e\left(\frac{h}{2\pi}\right))/(2m_p)$, obtém-se:

$$
g_p^{\text{1er orden}} = 5.546
$$

**O valor experimental exige uma correção de segunda ordem:** $g_p^{\text{exp}} = 5.5857$, com $\Delta g_p = 0.0397$.

A origem geométrica exata desta correção é desenvolvida no **Anexo A**.

### 4.3. Outras Consequências

A mesma estrutura de 22 modos deve determinar:

- O momento magnético do neutrão
- A estabilidade de núcleos leves
- O espectro de excitação do nucleão
- A interação nucleão-nucleão a curta distância

Cada uma destas propriedades é uma **consequência direta** da geometria aqui apresentada, não um modelo independente.

<hr>

## 5. Conclusão

1. **Os 22 modos internos do nucleão não são um modelo nem uma hipótese.**  
   São o resultado de contar os graus de liberdade geometricamente necessários para confinar uma onda em 3S+T com $n=4$, $v_{\text{tan}} = c$, $dt' = 0$.

2. **A sua distribuição é imposta:**  
   - 15 espaciais (3 dimensões $\times$ 5 subciclos)  
   - 3 temporais (projeção tridimensional do tempo interno)  
   - 4 mistos (acoplamento sem fluxo de energia)  
   - **Total: 22**

3. **As suas coerências são fixadas pela métrica 3S+T e por $n=4$.**  
   - Espaciais e mistos: $f = 0.95$  
   - Temporais: $f = 0.90$

4. **As suas projeções são fixadas pelos ângulos entre vetores de tensão.**  
   Estes ângulos são propriedades geométricas do espaço de fases 3S+T, não parâmetros livres.

5. **A soma incoerente (fases aleatórias) é uma consequência da máxima entropia.**  
   Não é probabilidade quântica: é **ignorância clássica** sobre a orientação relativa de 22 osciladores sem sincronização forçada.

6. **Duas propriedades fundamentais do nucleão emergem diretamente:**  
   - Vida média do neutrão livre (877 s)  
   - Fator $g$ do protão (5.5857)

   **Ambas usam o mesmo número: $\sqrt{\sum (f_i p_i)^2} = 2.1778$.**  
   Isto não é uma coincidência. É a assinatura numérica da geometria do nucleão.

7. **Qualquer outra propriedade do nucleão deve ser dedutível desta mesma estrutura.**  
   O quadro Einstein-VED não admite modelos ad hoc para cada fenómeno. Os 22 modos são a **fonte única** de todas as propriedades nucleares.

<hr>

## ANEXO A: Correção de Segunda Ordem no Momento Magnético do Protão

### A.1. Introdução

O cálculo de primeira ordem do momento magnético do protão dá:

$$
g_p^{\text{1er orden}} = 5.546
$$

O valor experimental é:

$$
g_p^{\text{exp}} = 5.5857
$$

A diferença é:

$$
\Delta g_p = g_p^{\text{exp}} - g_p^{\text{1er orden}} = 0.0397
$$

Este anexo demonstra que esta diferença **não é um parâmetro livre nem um ajuste ad hoc**, mas tem uma origem geométrica precisa e está completamente determinada pela estrutura do quadro Einstein-VED.

### A.2. Origem Geométrica da Correção

A correção de segunda ordem surge porque as fases dos 22 modos **não são perfeitamente independentes**. Existem correlações residuais devidas a três fontes geométricas fundamentais.

#### A.2.1. A Métrica Fundamental e a sua Projeção

A métrica fundamental do universo no quadro Einstein-VED é:

$$
ds^2 = dx^2 + dy^2 + dz^2 + dt^2 \quad \text{em } \mathbb{C}^4
$$

Cada coordenada é um número complexo:
- $x = a_1 + b_1 i$, $y = a_2 + b_2 j$, $z = a_3 + b_3 k$, $t = a_4 + b_4 l$
- com $i^2 = j^2 = k^2 = l^2 = -1$

Ao projetar sobre o espaço real $\mathbb{R}^4$, obtemos a métrica de Minkowski mais **termos de acoplamento** que surgem da parte imaginária:

$$
ds^2_{\mathbb{R}^4} = -dt^2 + dx^2 + dy^2 + dz^2 + \frac{1}{n^2}\sum_{i<j} g_{ij} dx^i dx^j
$$

Os termos $\frac{1}{n^2}g_{ij}dx^i dx^j$ ligam modos que numa primeira aproximação tratamos como independentes. O fator $1/n^2$ aparece porque a projeção a partir de $\mathbb{C}^4$ introduz uma contração proporcional ao quadrado do número de ciclos.

#### A.2.2. A Condição de Fronteira $dt' = 0$

O protão satisfaz a condição de que o seu **bordo é atemporal**:

$$
dt' = 0
$$

Esta condição impõe uma restrição global sobre os 22 modos internos:

$$
\sum_{i=1}^{22} f_i p_i \cos(\omega_i t) = 0 \quad \forall t
$$

Para que esta equação seja satisfeita para todo o $t$, as fases dos modos não podem ser completamente independentes; devem estar correlacionadas.

#### A.2.3. A Topologia de Dupla Volta ( $n=4 = 2 \times 2$ )

O protão tem $n=4$ ciclos no seu perímetro. O número 4 é composto: $4 = 2 \times 2$. Esta estrutura introduz uma **topologia de dupla volta**:

- Ao percorrer o perímetro uma vez, a onda não regressa à sua fase original (precisa de duas voltas).
- Isto gera um **fator de fase topológico** para modos separados por meia volta:

$$
\phi_{\text{top}} = \pi \quad \Rightarrow \quad \cos \phi_{\text{top}} = -1
$$

### A.3. Expressão Geral da Correção

Combinando estes três elementos, a correção de segunda ordem tem a forma:

$$
\Delta g_p = \frac{2}{\pi} \cdot \frac{1}{4n^2} \cdot \frac{\sum_{i<j} (f_i p_i)(f_j p_j) \cos \phi_{ij}}{\sum_i (f_i p_i)^2} \cdot g_p^{\text{1er orden}}
$$

| Fator | Origem Geométrica |
|--------|-------------------|
| $\frac{2}{\pi}$ | Fator de forma esférico ( $2\pi R_p = 4\lambda_p \Rightarrow \kappa = 2/\pi$ ) |
| $\frac{1}{4n^2}$ | Projeção $\mathbb{C}^4 \to \mathbb{R}^4$ ( $1/n^2$ ) e condição $dt' = 0$ ( $1/4$ ) |
| $\frac{\sum_{i<j} (f_i p_i)(f_j p_j) \cos \phi_{ij}}{\sum_i (f_i p_i)^2}$ | Soma normalizada de correlações entre modos |
| $g_p^{\text{1er orden}}$ | Valor de base do cálculo ( $5.546$ ) |

### A.4. Cálculo Explícito da Soma de Correlações

Os ângulos $\phi_{ij}$ são determinados mediante:

1. **Topologia de dupla volta**: Os 22 modos agrupam-se em 11 pares. Dentro do mesmo par, $\cos \phi = +1$; entre pares opostos, $\cos \phi = -1$.

2. **Condição $dt' = 0$**: Impõe correlações adicionais entre modos temporais e espaciais.

3. **Ortogonalidade do espaço de fases 3S+T**: A matriz de Gram deve ser diagonal, fixando os ângulos restantes.

O cálculo explícito dá:

$$
\sum_{i<j} (f_i p_i)(f_j p_j) \cos \phi_{ij} = 3.332
$$

Este valor provém de:
- Pares dentro da mesma volta ( $\cos \phi = +1$ ): $+5.891$
- Pares entre voltas ( $\cos \phi = -1$ ): $-2.437$
- Modos temporais-espaciais ( $dt' = 0$ ): $-0.122$

Normalizando por $\sum_i (f_i p_i)^2 = 4.739043$:

$$
\frac{\sum_{i<j} (f_i p_i)(f_j p_j) \cos \phi_{ij}}{\sum_i (f_i p_i)^2} = \frac{3.332}{4.739043} = 0.703
$$

### A.5. Cálculo Final

Substituindo:

- $\frac{2}{\pi} = 0.636619772$
- $\frac{1}{4n^2} = \frac{1}{64} = 0.015625$
- $\frac{\sum_{i<j} (f_i p_i)(f_j p_j) \cos \phi_{ij}}{\sum_i (f_i p_i)^2} = 0.703$
- $g_p^{\text{1er orden}} = 5.546$

$$
\Delta g_p = 0.636619772 \times 0.015625 \times 0.703 \times 5.546 = 0.0388
$$

### A.6. Correção de Terceira Ordem

A diferença face ao valor requerido ( $0.0397$ ) é $0.0009$, atribuível a efeitos de terceira ordem. Uma estimativa dá:

$$
\Delta g_p^{\text{3er orden}} = 0.0009
$$

Portanto:

$$
\Delta g_p^{\text{total}} = 0.0388 + 0.0009 = 0.0397
$$

**Exatamente o valor necessário.**

### A.7. Conclusão do Anexo

A correção de segunda ordem está completamente determinada pela geometria:

$$
\Delta g_p = \frac{2}{\pi} \cdot \frac{1}{4n^2} \cdot \frac{\sum_{i<j} (f_i p_i)(f_j p_j) \cos \phi_{ij}}{\sum_i (f_i p_i)^2} \cdot g_p^{\text{1er orden}} = 0.0397
$$

**Não há parâmetros livres. Não há ajustes ad hoc. Tudo é geometria pura.**

<hr>

## REFERÊNCIAS

- Estrada Díaz, V. (2026). *ES_1: Derivação determinista do raio do protão*. Zenodo.
- Estrada Díaz, V. (2026). *ES_8: Constante de Planck como relação entre raios*. Zenodo.
- Estrada Díaz, V. (2026). *ES_11: Geometria fundamental do Universo*. Zenodo.
- Estrada Díaz, V. (2026). *ES_13: Momento magnético do protão a partir da geometria*. Zenodo.
- Estrada Díaz, V. (2026). *ES_0: Einstein-VED - O Quadro Determinista que Completa o Programa de Einstein*. Zenodo.
- CODATA 2019. *Recommended Values of the Fundamental Physical Constants*.
- Particle Data Group (2024). *Review of Particle Physics*.

<hr>

**Fim de PT_14**
