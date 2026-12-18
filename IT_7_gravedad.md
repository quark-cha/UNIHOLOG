# IT_7: La gravità come relazione geometrica tra raggi

## Quadro Einstein–VED

**Autore:** Víctor Estrada Díaz  
**DOI:** https://doi.org/10.5281/zenodo.17172925

## 1. Introduzione

In Einstein–VED, la materia è interpretata come onda confinata e l'energia libera come onda non confinata. La stabilità richiede la chiusura esatta di un numero intero di cicli:

$$
L=n\lambda,\qquad n\in\mathbb{N}^{+}
$$

Il numero $n$ rappresenta i cicli o gradi di libertà del confinamento.

IT_4 deduce il raggio geometrico $R_{\mathrm{VED}}$ dalle relazioni di Einstein e Planck e dalla condizione di chiusura dell'onda. Il raggio di Schwarzschild descrive invece una relazione gravitazionale associata alla stessa massa.

**I raggi sono diversi e non vi è motivo di uguagliarli.** IT_7 esprime una stessa massa nelle due geometrie, isolando $M_{\mathrm{VED}}$ e $M_{\mathrm{Sch}}$ e imponendo l'uguaglianza delle masse, non dei raggi.

## 2. Deduzione del raggio Einstein–VED da IT_4

Partiamo da:

$$
E=Mc^2=h\nu
$$

Quindi:

$$
\nu=\frac{Mc^2}{h},\qquad \lambda=\frac{c}{\nu}=\frac{h}{Mc}
$$

Applicando la chiusura e la relazione tra perimetro e raggio:

$$
L=n\lambda=2\pi R_{\mathrm{VED}}
$$

Si ottiene:

$$
\boxed{R_{\mathrm{VED}}=\frac{n\lambda}{2\pi}=\frac{nh}{2\pi Mc}}
$$

Il raggio VED deriva da IT_4, non dalla gravità. Per $n$ fissato:

$$
R_{\mathrm{VED}}\propto\frac{1}{M}
$$

Si conservano esclusivamente la costante di Planck $h$ e il fattore geometrico $2\pi$.

## 3. Il raggio di Schwarzschild

$$
\boxed{R_{\mathrm{Sch}}=\frac{2GM}{c^2}}
$$

Per $G$ costante:

$$
R_{\mathrm{Sch}}\propto M
$$

Quindi, mentre $R_{\mathrm{VED}}$ diminuisce con la massa, $R_{\mathrm{Sch}}$ aumenta. **I raggi non sono uguali né devono esserlo.**

## 4. La stessa massa espressa in due geometrie

Isoliamo la massa nell'espressione VED:

$$
R_{\mathrm{VED}}=\frac{nh}{2\pi Mc}
\quad\Longrightarrow\quad
\boxed{M_{\mathrm{VED}}=\frac{nh}{2\pi cR_{\mathrm{VED}}}}
$$

Questa espressione contiene $n$, ma non $G$.

Isoliamo ora la massa nel raggio di Schwarzschild:

$$
R_{\mathrm{Sch}}=\frac{2GM}{c^2}
\quad\Longrightarrow\quad
\boxed{M_{\mathrm{Sch}}=\frac{c^2R_{\mathrm{Sch}}}{2G}}
$$

Questa seconda espressione contiene $G$, ma non $n$.

La massa fisica descritta è una sola:

$$
\boxed{M=M_{\mathrm{VED}}=M_{\mathrm{Sch}}}
$$

Dunque:

$$
\boxed{\frac{nh}{2\pi cR_{\mathrm{VED}}}=\frac{c^2R_{\mathrm{Sch}}}{2G}}
$$

**L'uguaglianza collega le geometrie attraverso una stessa massa e mai attraverso una presunta uguaglianza dei raggi.**

## 5. Prodotto geometrico e invarianza rispetto alla massa

Isolando $G$ nell'uguaglianza delle masse:

$$
G=\frac{\pi c^3R_{\mathrm{VED}}R_{\mathrm{Sch}}}{nh}
$$

Compare così il prodotto geometrico:

$$
\widetilde n(n)=R_{\mathrm{VED}}R_{\mathrm{Sch}}
$$

Sostituendo entrambi i raggi, con $G$ fissata:

$$
\widetilde n(n)=\frac{nh}{2\pi Mc}\cdot\frac{2GM}{c^2}
=\boxed{\frac{nhG}{\pi c^3}}
$$

La massa si cancella esattamente. A $n$ e $G$ fissati:

$$
\boxed{\frac{\partial\widetilde n(n)}{\partial M}=0}
$$

Il prodotto non dipende dalla massa utilizzata per sondarlo. In questo senso collega le scale microscopiche e quelle gravitazionali estreme.

## 6. Verifica con il protone e un buco nero di 100.000 masse solari

Per verificare il riferimento gravitazionale universale utilizziamo $n=2$ in entrambi i casi, senza confonderlo con il confinamento interno del protone, che in IT_4 è $n=4$.

Costanti utilizzate:

$$
h=6.62607015\times10^{-34}\ \mathrm{J\,s}
$$

$$
c=299792458\ \mathrm{m/s}
$$

$$
G=6.67430\times10^{-11}\ \mathrm{m^3\,kg^{-1}\,s^{-2}}
$$

### 6.1. Protone

$$
M_p=1.67262192595\times10^{-27}\ \mathrm{kg}
$$

$$
R_{\mathrm{VED}}(n=2)=\frac{h}{\pi M_pc}\approx4.206\times10^{-16}\ \mathrm{m}
$$

$$
R_{\mathrm{Sch}}=\frac{2GM_p}{c^2}\approx2.484\times10^{-54}\ \mathrm{m}
$$

$$
\boxed{R_{\mathrm{VED}}R_{\mathrm{Sch}}\approx1.045\times10^{-69}\ \mathrm{m^2}}
$$

Il raggio del protone in IT_4 utilizza la propria chiusura $n=4$:

$$
R_p=\frac{4h}{2\pi M_pc}\approx0.84123564\ \mathrm{fm}
$$

### 6.2. Buco nero di 100.000 masse solari

$$
M_{\mathrm{BH}}=100000M_\odot,\qquad
M_\odot=1.98847\times10^{30}\ \mathrm{kg}
$$

$$
M_{\mathrm{BH}}=1.98847\times10^{35}\ \mathrm{kg}
$$

$$
R_{\mathrm{VED}}(n=2)=\frac{h}{\pi M_{\mathrm{BH}}c}\approx3.535\times10^{-78}\ \mathrm{m}
$$

$$
R_{\mathrm{Sch}}=\frac{2GM_{\mathrm{BH}}}{c^2}\approx2.953\times10^8\ \mathrm{m}
$$

$$
\boxed{R_{\mathrm{VED}}R_{\mathrm{Sch}}\approx1.045\times10^{-69}\ \mathrm{m^2}}
$$

### 6.3. Confronto

| Grandezza | Protone | Buco nero di 100.000 masse solari |
|---|---:|---:|
| Massa (kg) | $1.67262\times10^{-27}$ | $1.98847\times10^{35}$ |
| $R_{\mathrm{VED}}$ (m), $n=2$ | $4.206\times10^{-16}$ | $3.535\times10^{-78}$ |
| $R_{\mathrm{Sch}}$ (m) | $2.484\times10^{-54}$ | $2.953\times10^{8}$ |
| Prodotto (m²) | $\approx1.045\times10^{-69}$ | $\approx1.045\times10^{-69}$ |

Sebbene le masse differiscano di oltre sessanta ordini di grandezza, il prodotto è identico per il valore fissato di $n$. La dimostrazione esatta dell'indipendenza è già nella sezione 5; i due calcoli illustrano la proprietà.

## 7. Funzione gravitazionale G(n)

Dall'uguaglianza delle masse abbiamo ottenuto:

$$
G=\frac{\pi c^3}{nh}R_{\mathrm{VED}}R_{\mathrm{Sch}}
$$

Mantenendo fisso un prodotto geometrico universale $\widetilde n$, la dipendenza gravitazionale dal confinamento si esprime come:

$$
\boxed{G(n)=\frac{\pi c^3\widetilde n}{nh}}
$$

E quindi:

$$
G(n)\propto\frac{1}{n}
$$

### 7.1. Identificazione del caso universale

Nella costruzione Einstein–VED, il riferimento gravitazionale universale viene identificato con due cicli o gradi di libertà, imponendo:

$$
\boxed{G(2)=G}
$$

Dall'espressione precedente:

$$
G=\frac{\pi c^3\widetilde n}{2h}
$$

Si ottiene:

$$
\boxed{\widetilde n=\frac{2hG}{\pi c^3}}
$$

Sostituendo nella funzione:

$$
G(n)=\frac{\pi c^3}{nh}\frac{2hG}{\pi c^3}
$$

Quindi:

$$
\boxed{G(n)=\frac{2G}{n}}
$$

Per $n>0$:

$$
\boxed{G(n)=G\iff n=2}
$$

**In questa funzione normalizzata, $n=2$ è il caso universale perché è l'unico valore che riproduce $G$.** L'identificazione preliminare di due gradi di libertà fissa la normalizzazione; non deriva dalla sola uguaglianza delle masse.

### 7.2. Limite di onda libera

$$
\boxed{\lim_{n\to\infty}G(n)=\lim_{n\to\infty}\frac{2G}{n}=0}
$$

Nel quadro Einstein–VED, questo limite è interpretato come onda libera, identificata con l'energia non confinata.

## 8. La costante ñ e la lunghezza di Planck

La lunghezza di Planck soddisfa:

$$
\ell_P^2=\frac{hG}{2\pi c^3}
$$

Per il caso gravitazionale universale $n=2$:

$$
\widetilde n=\frac{2hG}{\pi c^3}=4\frac{hG}{2\pi c^3}
$$

Da cui:

$$
\boxed{\widetilde n=\widetilde n(2)=4\ell_P^2}
$$

E con i raggi calcolati per questo riferimento:

$$
\boxed{R_{\mathrm{VED}}R_{\mathrm{Sch}}=4\ell_P^2\qquad(n=2)}
$$

Il suo valore approssimato è:

$$
\widetilde n\approx1.045\times10^{-69}\ \mathrm{m^2}
$$

L'uguaglianza è algebricamente esatta nelle definizioni utilizzate; la valutazione numerica usa il valore misurato di $G$.

## 9. Famiglia ñ(n) e costante universale ñ

È indispensabile distinguere le due costruzioni.

**Con $G$ fissata nel raggio convenzionale di Schwarzschild**, variando $n$ si ottiene:

$$
\boxed{\widetilde n(n)=\frac{nhG}{\pi c^3}}
$$

Questi prodotti sono indipendenti dalla massa, ma dipendono da $n$.

**Con il prodotto universale $\widetilde n=\widetilde n(2)$ fissato**, la funzione gravitazionale è:

$$
G(n)=\frac{2G}{n}
$$

Il raggio gravitazionale corrispondente a questa funzione è:

$$
R_{\mathrm{Sch}}(n)=\frac{2G(n)M}{c^2}
$$

In questo caso:

$$
R_{\mathrm{VED}}(n)R_{\mathrm{Sch}}(n)
=\frac{nhG(n)}{\pi c^3}
=\frac{2hG}{\pi c^3}
$$

Quindi:

$$
\boxed{R_{\mathrm{VED}}(n)R_{\mathrm{Sch}}(n)=\widetilde n=4\ell_P^2}
$$

**Esiste una famiglia $\widetilde n(n)$ quando si utilizza $G$ fissata, ma un'unica costante universale di riferimento $\widetilde n=\widetilde n(2)$.** La famiglia non va confusa con il prodotto mantenuto fisso per definire $G(n)$.

## 10. Interpretazione olografica

In Einstein–VED, $n$ rappresenta i gradi di libertà o cicli del confinamento.

In IT_4, il protone possiede un confinamento interno di quattro chiusure geometriche:

- XT.
- YT.
- ZT.
- XYZ.

Da cui:

$$
n_{\mathrm{protón}}=4
$$

In IT_7, il caso di riferimento della gravità universale è:

$$
n_{\mathrm{gravedad}}=2
$$

I due numeri non descrivono lo stesso livello di confinamento. Nell'interpretazione del quadro, i due gradi di libertà gravitazionali indicano una struttura olografica universale, mentre il protone conserva le proprie quattro chiusure.

La funzione e l'invariante corrispondenti sono:

$$
\boxed{G(2)=G,\qquad \widetilde n=4\ell_P^2}
$$

L'identificazione con un'olografia a due gradi di libertà è l'interpretazione fisica proposta da Einstein–VED a partire dalla normalizzazione; l'identità algebrica da sola non è una prova indipendente che l'universo sia olografico.

## 11. Risultati

**Raggio di confinamento dedotto in IT_4:**

$$
\boxed{R_{\mathrm{VED}}=\frac{nh}{2\pi Mc}}
$$

**Raggio gravitazionale di Schwarzschild:**

$$
\boxed{R_{\mathrm{Sch}}=\frac{2GM}{c^2}}
$$

**La stessa massa nelle due geometrie:**

$$
\boxed{M=M_{\mathrm{VED}}=M_{\mathrm{Sch}}}
$$

**Prodotto geometrico a $G$ fissata:**

$$
\boxed{\widetilde n(n)=\frac{nhG}{\pi c^3}}
$$

**Funzione gravitazionale con invariante universale fissato:**

$$
\boxed{G(n)=\frac{\pi c^3\widetilde n}{nh}=\frac{2G}{n}}
$$

**Valore universale e limite di onda libera:**

$$
\boxed{G(2)=G,\qquad \lim_{n\to\infty}G(n)=0}
$$

**Costante geometrica universale:**

$$
\boxed{\widetilde n=\widetilde n(2)=4\ell_P^2}
$$

## 12. Conclusione

IT_7 non parte dal confronto o dall'uguaglianza di raggi diversi. Esprime **una stessa massa** attraverso due geometrie e richiede che le due espressioni della massa coincidano.

Isolando $M_{\mathrm{VED}}$ e $M_{\mathrm{Sch}}$ e stabilendo la loro uguaglianza, emerge la relazione tra $n$, $G$ e il prodotto dei raggi.

Questo prodotto elimina esattamente la dipendenza dalla massa, come illustrano i calcoli per il protone e un buco nero di 100.000 masse solari.

Mantenendo fisso l'invariante geometrico e utilizzando la condizione di riferimento di due gradi di libertà, si ottiene:

$$
\boxed{G(n)=\frac{2G}{n}}
$$

Dalla funzione risulta che soltanto $n=2$ riproduce la costante universale $G$, mentre il limite di onda libera tende a zero.

Infine, la costante geometrica di riferimento si esprime come:

$$
\boxed{\widetilde n=4\ell_P^2}
$$

L'interpretazione Einstein–VED associa il caso gravitazionale a due gradi di libertà a una struttura olografica universale.

## 13. Riferimenti

- Víctor Estrada Díaz. **Einstein–VED / UNIHOLOG**: https://doi.org/10.5281/zenodo.17172925
- **IT_4:** *Einstein–VED: Deduzione deterministica del protone e formula R_VED*.
- **CODATA, costanti fondamentali:** https://physics.nist.gov/cuu/Constants/
- **Catalogo Einstein–VED / UNIHOLOG:** https://estradad.es/catalogo.php

---

**Fine di IT_7**
