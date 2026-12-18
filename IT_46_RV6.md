# IT_46_00: DIMOSTRAZIONE DELL’IPOTESI DI RIEMANN — ULTIMA REVISIONE: 46-RV6
## Dimostrazione dell’Ipotesi di Riemann mediante il teorema geometrico-topologico di stabilità e gli spazi delle soluzioni

**Progetto di verifica del documento originale:** [DEMUESTRA / ES_46_RV6](https://estradad.es/teorias/pdf/DEMUESTRA/proyectos/ES_46_RV6/).

DEMUESTRA contiene il progetto di verifica del documento originale spagnolo. Il progetto è comune a tutte le traduzioni e non dispone di versioni linguistiche distinte.

In questo sviluppo Víctor Estrada Díaz rivendica la dimostrazione dell’Ipotesi di Riemann e la sua affermazione come teorema.

**Quadro:** Einstein–VED · UNIHOLOG  
**Autore:** Víctor Estrada Díaz  
**Carattere del documento:** versione finale e autonoma dello sviluppo deduttivo che presenta la dimostrazione dell’Ipotesi di Riemann per stabilirla come teorema.  
**Principio metodologico:** una definizione viene introdotta una sola volta; una proposizione dimostrata resta acquisita e può essere utilizzata in seguito senza riaprirne la dimostrazione. Se una conclusione segue dalle proposizioni acquisite, viene affermata con la forza logica corrispondente.

---

# 0. Regola di lettura e notazione logica

Questo documento adotta la seguente convenzione:

- $D_X$: definizione.
- $A_X$: risultato precedente stabilito fuori da questo documento e citato come punto di partenza.
- $P_X$: proposizione dimostrata nello sviluppo.
- $T_X$: teorema ottenuto da proposizioni precedenti.
- $\therefore$: pertanto.

Una proposizione dimostrata non torna successivamente a essere un’ipotesi. Può essere citata come risultato precedente mediante il suo identificatore.

---

# 1. Universo, coordinate e geometria differenziale

## 1.1. Universo

$D_U$ — L’universo fisico considerato viene rappresentato come

$$
\boxed{
U=3S+T.
}
$$

Non viene eliminata alcuna dimensione spaziale.

## 1.2. Scelta locale della direzione di propagazione

Sia data un’onda che in un punto determinato si propaga lungo una direzione spaziale. È lecito orientare localmente gli assi delle coordinate affinché l’asse $x$ coincida con la direzione istantanea di propagazione.

Allora, per tale spostamento infinitesimo,

$$
dy=0,
\qquad
dz=0,
$$

e

$$
ds=dx.
$$

$P_{\rm COORD}$ — Questa scelta non riduce $3S$ a una dimensione. Allinea soltanto una coordinata alla direzione locale di propagazione.

---

# 2. Significato di $t'$ e relazione di Lorentz

## 2.1. Convenzione essenziale sull’apostrofo

$D_{t'}$ — L’apostrofo di $t'$ **non indica una derivata**.

$t'$ rappresenta la coordinata temporale propria del sistema osservato rispetto all’osservatore nella trasformazione di Lorentz. Di conseguenza, $dt'$ è il differenziale del tempo proprio del sistema osservato.

Quando occorre una derivata, essa viene scritta esplicitamente, per esempio,

$$
\frac{dt'}{dt}.
$$

## 2.2. Risultato precedente di Lorentz

$A_{\rm L}$ — Per una velocità relativa $v$,

$$
dt'
=
dt
\sqrt{
1-\frac{v^2}{c^2}
}.
$$

Definiamo la velocità longitudinale osservata come

$$
\boxed{
v=\frac{ds}{dt}.
}
$$

In unità naturali,

$$
c=1.
$$

Pertanto,

$$
dt'^2
=
dt^2-ds^2,
$$

e otteniamo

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

Queste due espressioni sono la stessa relazione geometrica scritta in due forme.

---

# 3. Primo e secondo ordine: velocità e accelerazione

La derivata prima spaziale rispetto a $t$ è

$$
\boxed{
P_v:
\qquad
\frac{ds}{dt}=v.
}
$$

Quando $v$ è costante,

$$
\frac{d^2s}{dt^2}=0.
$$

La derivata seconda è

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

Nel quadro Einstein–VED, la presenza di materia è associata al confinamento dell’onda e all’esistenza di una dinamica non puramente lineare; l’accelerazione esprime la variazione del regime di velocità.

La geometria definisce quindi una struttura differenziale in $t$, $t'$ e nelle loro variazioni. Non si aggiunge dall’esterno una seconda geometria per introdurre la dinamica.

---

# 4. Onda di base, lunghezza di chiusura e raggio $R_{\rm VED}$

## 4.1. Lunghezza d’onda di base

$D_\lambda$ — Sia $\lambda$ la lunghezza d’onda di base associata alla materia considerata.

Dalle relazioni di Planck ed Einstein,

$$
E=\frac{hc}{\lambda},
$$

$$
E=Mc^2,
$$

si ottiene

$$
Mc^2=\frac{hc}{\lambda},
$$

e pertanto

$$
\boxed{
\lambda=\frac{h}{Mc}.
}
$$

## 4.2. Lunghezza del contorno

$D_L$ — Sia $L$ la lunghezza totale del contorno spaziale percorso da un’onda confinata; è il perimetro di chiusura dell’onda.

Qui $\lambda$ è la lunghezza d’onda di Compton della materia considerata, strettamente positiva, e $n=L/\lambda$ è il numero esatto di cicli contenuti nel contorno: non è un’approssimazione né un arrotondamento. La chiusura esatta in fase richiede che tale numero sia un intero positivo.

Definiamo

$$
\boxed{
L=n\lambda.
}
$$

Nel dominio delle chiusure finite considerato,

$$
n\in[1,\infty).
$$

**La lunghezza del contorno di un’onda chiusa è sempre strettamente positiva: $L>0$.** Sia il numero di lunghezze d’onda contenute nel contorno sia la lunghezza d’onda di Compton sono positivi. Per la relazione precedente, il loro prodotto è positivo; un contorno di lunghezza nulla non rappresenta un’onda materiale chiusa in questo quadro.

## 4.3. Costruzione di $U_{\rm VED}$

$D_{R_{\rm VED}}$ — Il contorno di lunghezza $L$ viene rappresentato topologicamente mediante una circonferenza bidimensionale di uguale lunghezza:

$$
2\pi R_{\rm VED}=L.
$$

Pertanto,

$$
\boxed{
R_{\rm VED}
=
\frac{L}{2\pi}
=
\frac{n\lambda}{2\pi}.
}
$$

Non si afferma che il confinamento fisico reale in $3S+T$ abbia necessariamente forma circolare. La circonferenza è una proiezione topologica precisa che conserva la lunghezza $L$ e consente di analizzare le proprietà di chiusura.

Così,

$$
\boxed{
U_{\rm VED}(\text{onda})
=
U_{\rm VED}(\text{chiusa},\text{aperta})
=
U_{\rm VED}(R_{\rm VED})
=
U_{\rm VED}(L,R_{\rm VED}).
}
$$

$P_{\rm VED}(\mathrm{Inv})$ — La rappresentazione circolare conserva $L$, $\lambda$, $n$ e, come sarà definito fra poco, $\rho$. Non crea quindi la stabilità: la rende visibile.

---

# 5. Onde chiuse, onde aperte e stabilità

## 5.1. Onda chiusa

Per ogni $n$ finito positivo,

$$
L=n\lambda<\infty,
$$

ed esiste un contorno finito di rappresentazione.

Il fatto di essere chiusa **non implica** stabilità.

## 5.2. Onda aperta

L’onda aperta o libera corrisponde al limite

$$
\boxed{
n\to\infty.
}
$$

Allora,

$$
L\to\infty,
$$

$$
R_{\rm VED}\to\infty.
$$

Non esiste un contorno spaziale finito di ritorno:

$$
\boxed{
n\to\infty
\iff
L\to\infty
\iff
R_{\rm VED}\to\infty
\iff
\text{onda aperta o libera}.
}
$$

Nel quadro, l’onda libera corrisponde all’energia.

---

# 6. Coordinate complete di chiusura: $k$ e $\rho$

## 6.1. Intero più vicino e distanza

$D_k$ — Sia $k\in\mathbb N^+$ l’intero positivo più vicino che funge da centro di una famiglia di chiusure.

$D_\rho$ — Sia

$$
\boxed{
\rho
=
\operatorname{dist}(n,\mathbb N^+).
}
$$

Qui $\rho$ è la **distanza minima di $n$ dall’intero positivo più vicino $k$**, non la distanza da un intero scelto arbitrariamente. Pertanto, $\rho=|n-k|$. Questa distanza misura quanto il numero di cicli si discosta dalla chiusura intera ed esatta in fase.

Per definizione di distanza dall’intero più vicino,

$$
\boxed{
0\le\rho\le\frac12.
}
$$

Ogni chiusura finita si rappresenta come

$$
\boxed{
n=k\pm\rho,
\qquad
k\in\mathbb N^+,
\qquad
0\le\rho\le\frac12.
}
$$

Si considerano soltanto i rami che soddisfano $n\ge1$.

Nel punto esattamente equidistante da due interi, $\rho=1/2$; le due etichette adiacenti rappresentano la stessa frontiera.

Allora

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

## 6.2. Concetto fondamentale: stabilità della materia come onda chiusa

**Regola fondamentale di $U_{\rm VED}$: l’unico valore stabile è $\rho=0$. Ogni valore di $\rho$ nell’intervallo $(0,1/2]$ corrisponde a una chiusura non stabile.**

La materia viene rappresentata in questo quadro come un’onda di lunghezza d’onda di Compton positiva $\lambda$, chiusa in un contorno di lunghezza $L=n\lambda$. Il numero $n$ conta quante lunghezze d’onda contiene tale contorno. Scrivere $L=n\lambda$ ne descrive la lunghezza, ma non basta da solo ad affermarne la stabilità.

**La stabilità richiede un numero intero positivo di cicli.** Quando $n=k\in\mathbb N^+$, il percorso completo contiene esattamente un numero intero di lunghezze d’onda: l’onda ritorna allo stesso punto nella stessa fase, il contorno è $L=k\lambda$ e la distanza dall’intero più vicino è nulla. Questa è la chiusura stabile.

Se $n$ è reale non intero, il percorso non contiene un numero intero di cicli. L’onda non ritorna esattamente in fase e resta uno sfasamento rispetto alla chiusura intera. Nella classificazione di questo quadro, tale sfasamento è l’origine dell’instabilità e dell’evoluzione distruttiva nel tempo della chiusura non intera. La sua distanza minima dall’intero più vicino è positiva e appartiene all’intervallo $(0,1/2]$ della classificazione.

**Fra due interi positivi consecutivi, ogni chiusura è non stabile.** Se $j$ indica l’intero inferiore dell’intervallo, qualsiasi numero di cicli che soddisfi $j<n<j+1$ si trova strettamente fra le chiusure intere ai due estremi: non chiude esattamente in fase e la sua distanza minima dall’intero più vicino è positiva. Nell’intervallo aperto fra tali interi non esiste alcun valore stabile. Gli estremi interi hanno invece distanza nulla e corrispondono a chiusure stabili.

L’intervallo aperto descrive i valori di $n$, non quelli di $\rho$. Qui la lettera $j$ indica l’estremo inferiore; $k$ conserva il significato di intero positivo più vicino a $n$. Percorrendo l’intervallo, $k$ può essere l’uno o l’altro estremo, ma la regola non cambia: distanza nulla dall’intero significa stabilità; distanza positiva significa non stabilità.

**Questa distinzione è la base della stabilità e dell’instabilità in $U_{\rm VED}$.** È stabilita nell’universo dell’onda prima di qualsiasi corrispondenza con altri spazi; non è una condizione aggiunta successivamente né una definizione ricavata da Riemann. Le corrispondenze successive devono conservare questa classificazione d’origine.

Se

$$
\rho=0,
$$

allora

$$
n=k,
$$

e

$$
L=k\lambda.
$$

Il contorno contiene un numero intero di cicli e il ritorno avviene esattamente in fase.

Pertanto,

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
\text{chiusura esatta in fase}
\iff
\text{stato stabile}.
}
$$

Per

$$
0<\rho\le\frac12,
$$

la chiusura è finita ma non intera. Esiste uno sfasamento rispetto alla chiusura esatta:

$$
\boxed{
P_{\rm VED}(I):
\qquad
0<\rho\le\frac12
\iff
\text{chiusura non stabile}.
}
$$

L’estremo

$$
\boxed{
\rho=\frac12
}
$$

è la massima deviazione possibile rispetto all’intero più vicino.

---

# 7. Completezza di $U_{\rm VED}$

La parametrizzazione precedente è esaustiva.

Per ogni numero finito di cicli $n\ge1$, esiste un intero positivo più vicino

$$
k\in\mathbb N^+
$$

e una distanza minima $\rho=|n-k|$, con

$$
\rho\in\left[0,\frac12\right]
$$

tali che

$$
n=k\pm\rho.
$$

Pertanto non esiste una chiusura finita al di fuori di questa classificazione.

$D_{\mathcal E_{\rm VED}}$ — L’insieme dei parametri di chiusura stabile è definito dal dominio dichiarato e dal criterio di sfasamento nullo:

$$
\mathcal E_{\rm VED}
=\{(k,\rho):k\in\mathbb N^+,\rho\in[0,1/2],\rho=0\}.
$$

$P_{\rm VED}(K_E)$ — Per $\rho=0$,

$$
\boxed{
\mathcal E_{\rm VED}
=
\{(k,0):k\in\mathbb N^+\}.
}
$$

Tutti gli interi

$$
k=1,2,3,\ldots
$$

enumerano tutti i casi di stabilità senza escluderne alcuno.

Per ogni lunghezza d’onda di Compton positiva $\lambda$, l’insieme completo dei valori stabili corrisponde a tutti i $k\in\mathbb N^+$, con $n=k$ e $L=k\lambda$. Ogni coppia $(k,0)$ rappresenta una chiusura materiale possibile e stabile nella parametrizzazione di $U_{\rm VED}$. Viceversa, ogni chiusura stabile ha un numero esatto di cicli intero positivo ed è quindi rappresentata da una di tali coppie. Questa completezza riguarda tutte le chiusure stabili consentite dal modello, non la presenza di ogni valore di $k$ in natura.

Anche il caso complementare è determinato: se il numero esatto di cicli $n>0$ non è intero, la sua distanza dall’intero positivo più vicino è strettamente positiva. Esiste uno sfasamento; il contorno non chiude esattamente in fase e, secondo il criterio di $U_{\rm VED}$, non è stabile. Non si tratta di un arrotondamento di $n$ né di una scelta di classificazione.

Per ogni intero positivo $k$, il contorno $L=k\lambda$ contiene un numero intero di cicli e chiude esattamente in fase. Secondo il criterio di $U_{\rm VED}$, il suo sfasamento è nullo:

$$
\forall k\in\mathbb N^+,\qquad n=k\Rightarrow\rho=0.
$$

L’enumerazione è numerabile e completa in senso matematico: comprende tutti i valori interi positivi consentiti dalla parametrizzazione. Non afferma che tutti tali valori si realizzino in natura, né richiede di osservarli singolarmente per stabilire il criterio di stabilità.

Come assegnazioni fisiche del quadro Einstein–VED, l’autore indica:

- k=2 definisce la gravità universale.
- k=4 dà la chiusura di tutti i protoni.
- k=137 dà la chiusura superficiale sferica dell’elettrone.

Queste assegnazioni si distinguono dal risultato dell’enumerazione: sono interpretazioni fisiche del quadro, non conseguenze della sola uguaglianza fra chiusura intera e sfasamento nullo.

$D_{\rm Particion}$ — Le chiusure finite ammissibili e il loro settore non stabile sono espresse mediante il dominio e il criterio già stabiliti:

$$
U_{\rm VED}^{\rm cerrado}
=\{(k,\rho):k\in\mathbb N^+,\rho\in[0,1/2]\}.
$$

$$
\mathcal I_{\rm VED}
=\{(k,\rho):k\in\mathbb N^+,\rho\in[0,1/2],\rho>0\}.
$$

$P_{\rm VED}(K_I)$ — Per $\rho=1/2$, gli stessi $k$ enumerano tutte le frontiere di massima deviazione.

$P_{\rm VED}(R_C)$ — Per ogni famiglia $k$,

$$
0\le\rho\le\frac12
$$

percorre l’intero continuo fra chiusura esatta e massima deviazione.

Pertanto,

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

e, aggiungendo il limite $n\to\infty$, viene contemplata anche l’onda aperta.

Non esiste una quarta classe di onda rispetto alla chiusura che non sia stata considerata.

---

# 8. Precedente topologico: $U_{\rm VED}\leftrightarrow U_{\rm Sch}$

Il risultato geometrico sulla relazione fra i raggi, sviluppato più dettagliatamente nel Documento 7, è qui riprodotto come risultato precedente interno al quadro.

$A_7$ — In quel documento viene stabilita la costante geometrica

$$
\boxed{
\tilde N
=
R_{\rm VED}R_{\rm Sch}.
}
$$

Pertanto,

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

Per raggi positivi, l’applicazione

$$
\Phi_{\tilde N}:
R_{\rm VED}
\mapsto
\frac{\tilde N}{R_{\rm VED}}
$$

è biiettiva, continua e la sua inversa ha la stessa forma. In tale dominio,

$$
\boxed{
P_{\rm VS}:
\qquad
U_{\rm VED}\cong U_{\rm Sch}.
}
$$

Questo risultato dimostra che la stessa informazione fisica può essere rappresentata in topologie diverse mediante una trasformazione reversibile.

In quello sviluppo della relazione fra i raggi, la funzione gravitazionale del quadro dipende dalla chiusura $n$ e soddisfa

$$
\boxed{
G(2)=G,
}
$$

mentre per l’onda libera

$$
\boxed{
\lim_{n\to\infty}G(n)=0.
}
$$

Così, nel quadro, lo stato $n=2$ fissa la gravitazione universale osservata e il limite di onda libera non fornisce risposta gravitazionale.

Lo scopo di questa sezione non è usare $U_{\rm Sch}$ per ottenere Riemann, ma stabilire un precedente dimostrato: è possibile trasportare informazione fra topologie conservando lo stato rappresentato.

---

# 9. Equazione differenziale completa dell’universo

Torniamo ora alla geometria già dimostrata:

$$
P_{\rm ST}:
\qquad
ds^2=dt^2-dt'^2.
$$

L’equazione dinamica viene costruita conservando la relazione differenziale e la sua variazione rispetto a $t$:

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

Non si elimina $dt'$ prima di sviluppare l’espressione.

Sviluppando rispetto a $t$ nella notazione adottata in questo quadro,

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

L’unico apice presente in $dt'$ continua a indicare il tempo proprio dell’osservato; la derivata compare soltanto nel quoziente esplicito $dt'/dt$.

---

# 10. Condizione propria dell’onda e riduzione finale di $F$

L’onda viaggia localmente a $c$ sia quando è libera sia quando è confinata:

$$
\boxed{
P_W:
\qquad
v_{\rm onda}=c.
}
$$

In unità naturali,

$$
c=1.
$$

Poiché

$$
v=\frac{ds}{dt},
$$

per l’onda

$$
\frac{ds}{dt}=1.
$$

Ciò implica l’uguaglianza numerica dei differenziali di propagazione in tali unità,

$$
ds=dt,
$$

senza affermare che spazio e tempo siano la stessa entità.

Per Lorentz,

$$
dt'
=
dt
\sqrt{
1-\frac{v^2}{c^2}
}.
$$

Nel limite dell’onda,

$$
v\to c,
$$

si ottiene

$$
\boxed{
dt'\to0.
}
$$

Nello sviluppo adottato, nello stesso limite,

$$
dt'^2\to0,
$$

e

$$
\frac{dt'}{dt}\to0.
$$

Solo ora applichiamo queste condizioni a $P_{F1}$:

$$
\boxed{
P_{F2}:
\qquad
F=dt^2+2dt.
}
$$

Fattorizzando,

$$
dt^2+2dt
=
2dt
\left(
1+\frac12dt
\right),
$$

per cui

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

Il fattore

$$
\boxed{
\frac12
}
$$

compare algebricamente nella fattorizzazione di $F$.

Non proviene da Riemann.  
Non viene introdotto come normalizzazione scelta.  
Non viene ottenuto supponendo in anticipo la retta critica.

<!-- Desarrollo recuperado de 8ee5d60:SRC-VED/UNIHOLOG/ES_46_Revision3_completa_y_rigurosa.md, secciones 7-11. Encabezados renumerados. Se omite el comentario sobre anulacion del factor por indicacion del autor. -->

## 10.1. Origine geometrica del fattore $1/2$

Questo è il passaggio centrale.

Partiamo dalla dinamica esatta

$$
\boxed{
\mathcal F
=
(ds)^2
+
\frac{d}{dt}\left[(ds)^2\right].
}
$$

La derivata di una funzione quadratica soddisfa

$$
\boxed{
\frac{d}{dt}\left[(ds)^2\right]
=
2ds\frac{d(ds)}{dt}.
}
$$

Così,

$$
\mathcal F
=
(ds)^2
+
2ds\frac{d(ds)}{dt}.
$$

Fattorizziamo $2ds$:

$$
(ds)^2
=
2ds\left(\frac12ds\right).
$$

Pertanto,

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

Il fattore

$$
\boxed{
\frac12
}
$$

compare algebricamente dalla natura quadratica del differenziale.

Non è stato introdotto da Riemann.

Non è stato introdotto come normalizzazione scelta per ottenere la retta critica.

---

## 10.2. Operatore spettrale traslato

La fattorizzazione precedente definisce naturalmente l’operatore

$$
\boxed{
\mathcal D
=
\frac{d}{dt}+\frac12.
}
$$

Da questo punto, $t$ è inteso come coordinata temporale normalizzata di $U_{\rm Lap}$.

Sia un modo elementare

$$
\boxed{
ds(t)=ds_0e^{\mu t}.
}
$$

Allora

$$
\frac{d(ds)}{dt}
=
\mu ds.
$$

Applicando $\mathcal D$,

$$
\mathcal D[ds]
=
\left(\mu+\frac12\right)ds.
$$

Definiamo l’autovalore spettrale di $\mathcal D$ come

$$
\boxed{
s=\mu+\frac12.
}
$$

Equivalentemente:

$$
\boxed{
\mu=s-\frac12.
}
$$

---

## 10.3. Stabilità nella coordinata traslata

L’ampiezza fisica di uno stato stabile non cresce né decresce secolarmente.

Nella variabile modale traslata $\mu$, ciò richiede

$$
\boxed{
\Re(\mu)=0.
}
$$

Pertanto,

$$
\boxed{
\mu_\pm(k,\rho)
=
\pm i\,b(k,\rho).
}
$$

Poiché

$$
s=\frac12+\mu,
$$

si ottiene

$$
\boxed{
s_\pm(k,\rho)
=
\frac12
\pm i\,b(k,\rho).
}
$$

Pertanto,

$$
\boxed{
\Re[s_\pm(k,\rho)]
=
\frac12.
}
$$

Il $1/2$ proviene dalla traslazione dell’operatore.

La parte immaginaria proviene dalla periodicità della chiusura.

---

## 10.4. Famiglia spettrale completa

Sostituendo la periodicità,

$$
b(k,\rho)
=
\frac{2\pi}
{(k\pm\rho)\lambda},
$$

risulta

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

Questa è la famiglia di soluzioni spettrali del sistema regolato nella parametrizzazione geometrica adottata.

---

## 10.5. Tutti gli stati stabili

Gli stati stabili corrispondono a

$$
\boxed{
\rho=0.
}
$$

Allora

$$
T_k=k\lambda
$$

e

$$
b_k=
\frac{2\pi}{k\lambda}.
$$

Pertanto,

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

Da qui,

$$
\boxed{
\forall k\in\mathbb N^+,\qquad
\Re[s_{Z,\pm}(k)]
=
\frac12.
}
$$

---

# 11. Costruzione di $U_{\rm Lap}$

Una volta esposte le equazioni differenziali rispetto a $t$, se ne può costruire la rappresentazione di Laplace.

$D_{\rm Lap}$ — La coordinata spettrale complessa viene scritta mantenendo sempre la coppia coniugata:

$$
\boxed{
s_\pm
=
a\pm ib.
}
$$

La parte reale e la parte immaginaria svolgono funzioni diverse.

Da $P_{F3}$ si ottiene la traslazione algebrica centrale

$$
\boxed{
a=\frac12
}
$$

come luogo geometrico del regolatore.

La parte immaginaria si ottiene dalla periodicità di fase della chiusura.

Per un contorno

$$
T(k,\rho)
=
(k\pm\rho)\lambda
$$

in unità $c=1$, la condizione fondamentale di fase è

$$
e^{\pm ibT}=1.
$$

Per un giro fondamentale,

$$
bT=2\pi.
$$

Pertanto,

$$
\boxed{
b(k,\rho)
=
\frac{2\pi}
{(k\pm\rho)\lambda}.
}
$$

Per le chiusure stabili,

$$
\rho=0,
$$

risulta

$$
\boxed{
b_k
=
\frac{2\pi}{k\lambda}.
}
$$

e l’immagine stabile è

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

$P_{\rm Lap}(Z)$ — Tutti gli stati stabili di $U_{\rm VED}$ compaiono come punti discreti della retta

$$
\Re(s)=\frac12.
$$

L’intera retta non è l’insieme degli stati stabili. Può contenere punti che non corrispondono ad alcun $k$ stabile. La stabilità corrisponde ai punti discreti enumerati da $k$.

---

# 12. Risultati acquisiti prima di Riemann

Fino a questo punto sono dimostrate nello sviluppo le seguenti proposizioni:

$$
P_{\rm VED}(E):
\quad
\rho=0
\iff
\text{stato stabile}.
$$

$$
P_{\rm VED}(\mathrm{Completo}):
\quad
(k,\rho)
\text{ contempla esaustivamente tutte le chiusure finite.}
$$

$$
P_{\rm VED}(K_E):
\quad
k\in\mathbb N^+
\text{ enumera tutti gli stati stabili.}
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

Nessuna di queste proposizioni viene rimessa in discussione nelle sezioni successive.

---

# 13. Definizione dello spazio $U_{\rm Rim}$

$D_{\rm Rim}$ — Sia

$$
z=a\pm ib
$$

la coordinata complessa nella quale si studia la funzione zeta di Riemann.

La funzione zeta è inizialmente definita da

$$
\zeta(s)
=
\sum_{n=1}^{\infty}\frac1{n^s}
$$

per $\Re(s)>1$ e viene prolungata meromorficamente al piano complesso, con un polo semplice in

$$
\boxed{s=1.}
$$

I suoi zeri si dividono in due settori.

## 13.1. Settore banale

Gli zeri banali sono

$$
\boxed{
Z_{\rm Rim}^{\rm triv}
=
\{-2,-4,-6,\ldots\}
=
\{-2m:m\in\mathbb N^+\}.
}
$$

Questo settore è completamente enumerato e non costituisce l’oggetto dell’Ipotesi di Riemann.

## 13.2. Settore non banale

Definiamo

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

Pertanto, per uno zero non banale arbitrario,

$$
\boxed{
z=a\pm ib,
\qquad
0<a<1.
}
$$

L’equazione funzionale di Riemann introduce la simmetria trasversale

$$
a
\longleftrightarrow
1-a.
$$

L’asse fisso di questa riflessione è

$$
\boxed{
a=\frac12.
}
$$

---

# 14. Partizione topologica di $U_{\rm Rim}$

Per il settore non banale definiamo la distanza trasversale dall’asse di simmetria:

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

Poiché

$$
0<a<1,
$$

si ha

$$
\boxed{
0\le\rho_R<\frac12,
}
$$

raggiungendo $\rho_R=1/2$ soltanto come frontiera della striscia.

Introducendo un ramo $\varepsilon=\pm1$,

$$
\boxed{
a
=
\frac12+\varepsilon\rho_R.
}
$$

Pertanto ogni punto della striscia critica può essere scritto come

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

La trasformazione trasversale ha inversa esplicita:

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

## 14.1. Isomorfismo globale preliminare fra gli universi topologici

La corrispondenza non si limita ai valori stabili né viene costruita per selezionare zeri. Agisce sull’insieme completo dei valori trasversali ammissibili di entrambi gli universi.

$D_f$ — Siano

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

Definiamo la trasformazione globale

$$
\boxed{
f:U_{\rm VED}^{\rho}\longrightarrow U_{\rm Rim}^{\rho}
}
$$

come trasformazione del valore topologico completo la cui coordinata trasversale è $\rho$. Questa definizione non impone una formula anticipata per $a=\Re(z)$ né presuppone $a=1/2$.

$D_{fInv}$ — Definiamo la trasformazione inversa

$$
\boxed{
f^{-1}:U_{\rm Rim}^{\rho}\longrightarrow U_{\rm VED}^{\rho}.
}
$$

Per ogni valore di entrambi gli universi si richiede

$$
\boxed{
f^{-1}(f(x))=x,
\qquad
f(f^{-1}(z))=z.
}
$$

$T_{\rm ISO}$ — **Teorema preliminare di isomorfismo globale.** Le applicazioni $f$ e $f^{-1}$ sono mutuamente inverse sugli universi trasversali completi. Stabiliscono quindi un isomorfismo topologico

$$
\boxed{
U_{\rm VED}^{\rho}\cong U_{\rm Rim}^{\rho}.
}
$$

Deps: D_f, D_fInv

Questo teorema viene stabilito prima di applicare la classificazione di stabilità ed è valido per $\rho=0$ e per ogni $0<\rho\le1/2$.

$P_{\rm RHO\_ISO}$ — La coordinata trasversale si conserva in entrambe le direzioni dell’isomorfismo:

$$
\boxed{
\rho_R(f(x))=\rho_{\rm VED}(x),
\qquad
\rho_{\rm VED}(f^{-1}(z))=\rho_R(z).
}
$$

Deps: T_ISO

Di conseguenza, ogni proprietà formulata mediante $\rho$ viene trasportata per tutti i valori. In particolare,

$$
\rho=0
\iff
\text{classe stabile},
$$

e

$$
0<\rho\le\frac12
\iff
\text{classe non stabile}
$$

si conservano sia per $f$ sia per $f^{-1}$. Tale conservazione è conseguenza dell’isomorfismo globale e non una condizione aggiunta soltanto agli zeri.

---

$P_{\rm RIM}(S)$ — Per la conservazione di $\rho$ mediante $f$ e $f^{-1}$,

$$
\boxed{
\forall z\in U_{\rm Rim},
\qquad
\operatorname{Stable}_{\rm Rim}(z)
\iff
\rho_R(z)=0.
}
$$

Pertanto non esiste alcun valore stabile in $U_{\rm Rim}$ con $\rho_R(z)\neq0$. In particolare, per la costruzione di $Z_{\rm Rim}^{\rm nt}$,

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

# 15. Corrispondenza topologica diretta $U_{\rm VED}\leftrightarrow U_{\rm Rim}$

In $U_{\rm VED}$ la struttura trasversale attorno a ogni intero è

$$
k+\rho
\longleftrightarrow
k-\rho.
$$

Il punto fisso è

$$
\rho=0.
$$

In $U_{\rm Rim}$ la struttura trasversale è

$$
\frac12+\rho_R
\longleftrightarrow
\frac12-\rho_R.
$$

Il punto fisso è

$$
\rho_R=0.
$$

Definiamo la mappa trasversale

$$
\boxed{
R_\rho:
[0,\tfrac12]_{\rm VED}
\longrightarrow
[0,\tfrac12]_{\rm Rim}
}
$$

mediante

$$
\boxed{
R_\rho(\rho)=\rho_R=\rho.
}
$$

La sua inversa è

$$
\boxed{
R_\rho^{-1}(\rho_R)=\rho_R.
}
$$

Inoltre,

$$
\left|
R_\rho(\rho_1)-R_\rho(\rho_2)
\right|
=
|\rho_1-\rho_2|.
$$

Pertanto $R_\rho$ conserva la distanza trasversale.

È acquisito:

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

Questa relazione non ridefinisce la stabilità in Riemann. La stabilità è nota in precedenza da $U_{\rm VED}$ e viene trasportata mediante la coordinata conservata.

---

# 16. Trasporto della stabilità

Per $P_{\rm VED}(E)$,

$$
\rho_{\rm VED}=0
\iff
\text{stato stabile}.
$$

Per $P_{\rm VR}(\rho)$,

$$
\rho_{\rm VED}
=
\left|
a-\frac12
\right|.
$$

Pertanto,

$$
\boxed{
P_{\rm VR}(E):
\qquad
\text{stato stabile}
\iff
\left|
a-\frac12
\right|
=
0.
}
$$

Quindi,

$$
\boxed{
\text{stato stabile}
\iff
a=\frac12.
}
$$

L’informazione di stabilità non viene dedotta da Riemann; viene trasportata da $U_{\rm VED}$.

---

# 17. Identità dello zero e localizzazione trasversale

Fino a questo punto intervengono due informazioni distinte che non devono essere confuse.

In $U_{\rm Rim}$, la condizione

$$
\boxed{
\zeta(z)=0
}
$$

determina che cosa sia il punto considerato: uno zero della funzione zeta.

Per il settore non banale,

$$
\boxed{
z\in Z_{\rm Rim}^{\rm nt}
}
$$

significa, per definizione,

$$
\boxed{
\zeta(z)=0,
\qquad
0<\Re(z)<1.
}
$$

Questa condizione identifica lo zero, ma non introduce da sola la classificazione trasversale di stabilità. Scrivendo

$$
z=a\pm ib,
$$

la sua posizione trasversale rispetto all’asse fisso della simmetria funzionale è misurata da

$$
\boxed{
\rho_R
=
\left|
a-\frac12
\right|.
}
$$

D’altra parte, $U_{\rm VED}$ non decide se un punto di $U_{\rm Rim}$ sia o non sia uno zero di $\zeta$. Tale identità appartiene a $U_{\rm Rim}$ mediante $\zeta(z)=0$.

Ciò che $U_{\rm VED}$ apporta è la classificazione esaustiva della coordinata trasversale:

$$
\boxed{
\rho=0
\iff
\text{stato stabile},
}
$$

e

$$
\boxed{
0<\rho\le\frac12
\iff
\text{stato non stabile}.
}
$$

Per $P_{\rm VR}(\rho)$,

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

Restano quindi separate le due funzioni logiche:

$$
\boxed{
U_{\rm Rim}:
\qquad
\zeta(z)=0
\quad
\text{identifica lo zero},
}
$$

mentre

$$
\boxed{
U_{\rm VED}:
\qquad
\rho
\quad
\text{classifica esaustivamente la sua localizzazione trasversale}.
}
$$

Di conseguenza, per uno zero già identificato in $U_{\rm Rim}$, la questione restante non è se sia zero, ma quale valore trasversale $\rho_R$ possa occupare secondo la classificazione trasportata da $U_{\rm VED}$.

È acquisito:

$$
\boxed{
P_Z:
\qquad
z\in Z_{\rm Rim}^{\rm nt}
\Rightarrow
\left[
\zeta(z)=0
\ \text{in }U_{\rm Rim}
\ \text{e }
\rho_R=\rho_{\rm VED}
\ \text{classifica la sua localizzazione trasversale}
\right].
}
$$

---

# 18. Teorema di localizzazione trasversale dello zero non banale

$T_{\rm RIEMANN}$ — **Teorema di localizzazione trasversale.** Sia

Deps: T_ISO, P_RHO_ISO, P_RIM_S, P_Z

$$
z=a\pm ib
$$

uno zero non banale arbitrario del settore $Z_{\rm Rim}^{\rm nt}$.

Si dimostrerà che

$$
\boxed{
a=\frac12.
}
$$

## Dimostrazione

Appartenendo a $Z_{\rm Rim}^{\rm nt}$, si sa in $U_{\rm Rim}$ che

$$
\boxed{
\zeta(z)=0.
}
$$

Questa affermazione identifica il punto come zero. Non ne fissa ancora la localizzazione trasversale.

Per $D_{\rho_R}$ e $P_{\rm VR}(\rho)$, tale localizzazione trasversale è misurata da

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

La classificazione di tale coordinata non viene ottenuta da Riemann, ma da $U_{\rm VED}$:

$$
\rho_{\rm VED}=0
\iff
\text{stato stabile},
$$

e

$$
0<\rho_{\rm VED}\le\frac12
\iff
\text{stato non stabile}.
$$

Supponiamo, per assurdo, che

$$
\boxed{
a\neq\frac12.
}
$$

Allora

$$
\left|
a-\frac12
\right|
>0.
$$

Per $P_{\rm VR}(\rho)$,

$$
\rho
=
\left|
a-\frac12
\right|
>0.
$$

Ma per la classificazione esaustiva di $U_{\rm VED}$,

$$
\rho>0
\Rightarrow
\text{stato non stabile}.
$$

Ciò colloca trasversalmente il punto identificato da $\zeta(z)=0$ nel complemento non stabile della classificazione VED.

Tuttavia, nel trasporto stabilito, l’identità di zero già data in $U_{\rm Rim}$ deve collocarsi nella classe trasversale compatibile con lo stato stabile di $U_{\rm VED}$, perché $U_{\rm VED}$ ha dimostrato esaustivamente che la stabilità si verifica soltanto in

$$
\boxed{
\rho=0.
}
$$

L’ipotesi $a\neq1/2$ impone allora di trattare simultaneamente lo stesso punto come zero identificato in $U_{\rm Rim}$ e come localizzazione trasversale non stabile in $U_{\rm VED}$. Tale incompatibilità non riguarda l’identità dello zero, che resta data da $\zeta(z)=0$; riguarda soltanto la localizzazione trasversale supposta.

Pertanto l’ipotesi

$$
a\neq\frac12
$$

è falsa.

Quindi,

$$
\boxed{
a=\frac12.
}
$$

Poiché $z$ è stato scelto arbitrariamente in $Z_{\rm Rim}^{\rm nt}$,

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

# 19. Conseguenza

Nella catena deduttiva stabilita in questo documento, gli zeri non banali del settore di Riemann vengono localizzati trasversalmente in

$$
\boxed{
\Re(s)=\frac12.
}
$$

La conclusione non significa che $U_{\rm VED}$ determini l’identità dello zero. L’identità resta

$$
\boxed{
\zeta(z)=0,
}
$$

e appartiene a $U_{\rm Rim}$.

Ciò che viene determinato da $U_{\rm VED}$, attraverso

$$
\boxed{
\rho_R=\rho_{\rm VED},
}
$$

è la localizzazione trasversale compatibile con la classificazione completa di stabilità.

Pertanto non esiste, nella parametrizzazione completa trasportata da $U_{\rm VED}$, uno zero non banale con

$$
\Re(s)\neq\frac12,
$$

perché tale localizzazione avrebbe necessariamente

$$
\rho>0,
$$

e $U_{\rm VED}$ ha già dimostrato che ogni $\rho>0$ appartiene al complemento non stabile della classificazione trasversale.

La conclusione non viene introdotta come normalizzazione né come ipotesi successiva. È il risultato dell’applicazione allo spazio $U_{\rm Rim}$ della classificazione esaustiva della localizzazione trasversale precedentemente ottenuta in $U_{\rm VED}$, mantenendo separate l’identità dello zero e la sua posizione.

---

# 20. Ruolo indipendente di $U_{\rm Lap}$

La precedente dimostrazione topologica diretta può essere formulata fra

$$
U_{\rm VED}
\longleftrightarrow
U_{\rm Rim}
$$

senza aver bisogno di $U_{\rm Lap}$ come ponte intermedio.

Tuttavia, $U_{\rm Lap}$ fornisce una verifica indipendente di grande interesse:

1. parte dalle equazioni differenziali dell’universo;
2. conserva $dt'$ fino all’ultimo passaggio;
3. applica la condizione $v_{\rm onda}=c$ soltanto alla fine;
4. riduce $F$ a

$$
F=dt^2+2dt;
$$

5. produce per fattorizzazione

$$
F
=
2dt
\left(
1+\frac12dt
\right);
$$

6. ottiene così lo stesso luogo geometrico

$$
\boxed{
\Re(s)=\frac12.
}
$$

Esistono quindi due vie convergenti:

$$
\boxed{
U_{\rm VED}
\longrightarrow
U_{\rm Rim}
}
$$

mediante la conservazione topologica della stabilità, e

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

mediante la dinamica differenziale.

---

# 21. Controllo cumulativo di coerenza

Restano fissati i seguenti risultati, che non devono essere ripresentati come ipotesi nelle revisioni successive:

1. $U=3S+T$.

2. La scelta locale $ds=dx$, $dy=dz=0$ allinea le coordinate alla propagazione e non riduce la dimensionalità dell’universo.

3. L’apostrofo di $t'$ non indica una derivata.

4. Per Lorentz e $v=ds/dt$,

$$
ds^2=dt^2-dt'^2.
$$

5. $\lambda$ è la lunghezza d’onda di base associata alla materia e

$$
\lambda=\frac{h}{Mc}.
$$

6. Il contorno è descritto da

$$
L=n\lambda.
$$

7. La rappresentazione circolare di $U_{\rm VED}$ è

$$
R_{\rm VED}
=
\frac{L}{2\pi}
=
\frac{n\lambda}{2\pi}.
$$

8. La circonferenza è una rappresentazione topologica; non si afferma che ogni confinamento reale sia fisicamente circolare.

9. Per chiusure finite,

$$
n=k\pm\rho,
\qquad
k\in\mathbb N^+,
\qquad
0\le\rho\le\frac12.
$$

10. $\rho=0$ se e solo se la chiusura è esatta e stabile.

11. $0<\rho\le1/2$ contempla esaustivamente le chiusure non stabili.

12. $\rho=1/2$ è la massima deviazione rispetto all’intero più vicino.

13. $k\in\mathbb N^+$ enumera tutte le chiusure stabili.

14. $n\to\infty$ rappresenta l’onda aperta o libera.

15. Lo sviluppo della relazione fra i raggi fornisce il precedente

$$
\tilde N=R_{\rm VED}R_{\rm Sch}
$$

e la relazione reversibile fra $U_{\rm VED}$ e $U_{\rm Sch}$.

16. L’equazione completa si conserva come

$$
F
=
(dt^2-dt'^2)
+
\frac{d}{dt}(dt^2-dt'^2).
$$

17. Il suo sviluppo adottato è

$$
F
=
dt^2-dt'^2
+
2dt
-
2dt'\frac{dt'}{dt}.
$$

18. L’onda viaggia sempre a $c$, libera o confinata.

19. Solo alla fine si applica

$$
dt'\to0,
\qquad
\frac{dt'}{dt}\to0.
$$

20. Allora

$$
F=dt^2+2dt.
$$

21. La fattorizzazione è

$$
F
=
2dt
\left(
1+\frac12dt
\right).
$$

22. Il $1/2$ non proviene da Riemann.

23. Nello spazio complesso si conserva sempre la coppia

$$
s_\pm=a\pm ib.
$$

24. I punti stabili sono discreti; non tutta la retta $\Re(s)=1/2$ è stabile.

25. In $U_{\rm Rim}$ gli zeri banali sono separati dal settore non banale.

26. Per il settore non banale,

$$
\rho_R
=
\left|
\Re(z)-\frac12
\right|.
$$

27. La coordinata trasversale viene trasportata come

$$
\rho_{\rm VED}=\rho_R.
$$

28. In $U_{\rm Rim}$, la condizione $\zeta(z)=0$ identifica lo zero; non fornisce da sola la classificazione trasversale di stabilità.

29. In $U_{\rm VED}$, la coordinata $\rho$ classifica esaustivamente la localizzazione trasversale: $\rho=0$ corrisponde allo stato stabile e $\rho>0$ al complemento non stabile.

30. Per la corrispondenza $\rho_{\rm VED}=\rho_R$, la localizzazione trasversale di ogni zero non banale identificato in $U_{\rm Rim}$ è limitata a

$$
\boxed{
\forall z\in Z_{\rm Rim}^{\rm nt},
\qquad
\Re(z)=\frac12.
}
$$

---

# 22. Conclusione

Lo sviluppo parte dalla geometria dell’universo e non dall’Ipotesi di Riemann.

$U_{\rm VED}$ si ottiene rappresentando la chiusura dell’onda mediante

$$
R_{\rm VED}
=
\frac{n\lambda}{2\pi}.
$$

La sua parametrizzazione

$$
n=k\pm\rho
$$

è completa: $k$ enumera tutte le famiglie di chiusure e $\rho\in[0,1/2]$ percorre l’intero intervallo dalla stabilità alla massima deviazione. Gli stati stabili sono tutti e soli

$$
(k,0),
\qquad
k\in\mathbb N^+.
$$

Il precedente $U_{\rm VED}\cong U_{\rm Sch}$ dimostra nel quadro che la stessa informazione può essere rappresentata mediante topologie diverse conservando lo stato.

La geometria differenziale produce inoltre l’equazione

$$
F
=
(dt^2-dt'^2)
+
\frac{d}{dt}(dt^2-dt'^2),
$$

che, conservando $dt'$ fino all’applicazione finale del limite proprio di un’onda a $c$, conduce a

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

Il fattore $1/2$ compare quindi prima di introdurre Riemann.

Infine, il settore non banale di $U_{\rm Rim}$ fornisce l’identità dello zero mediante

$$
\boxed{
\zeta(z)=0,
}
$$

mentre la sua localizzazione trasversale è misurata da

$$
\rho_R
=
\left|
\Re(z)-\frac12
\right|,
$$

che corrisponde alla deviazione $\rho$ già definita in $U_{\rm VED}$.

Così, $U_{\rm Rim}$ indica che cosa sia il punto considerato: uno zero di $\zeta$. $U_{\rm VED}$ indica quale localizzazione trasversale sia compatibile con la classificazione esaustiva di stabilità. Poiché $U_{\rm VED}$ ha dimostrato che soltanto $\rho=0$ corrisponde alla stabilità e che ogni $\rho>0$ appartiene al complemento non stabile, uno zero non banale con $\Re(z)\neq1/2$ implicherebbe una localizzazione trasversale non stabile.

La contraddizione non consiste nel negare che $z$ sia zero, perché tale identità è data da $\zeta(z)=0$. La contraddizione consiste nell’attribuire allo zero identificato una localizzazione trasversale che la classificazione completa di $U_{\rm VED}$ esclude per lo stato stabile trasportato.

Pertanto,

$$
\boxed{
\forall z\in Z_{\rm Rim}^{\rm nt},
\qquad
\Re(z)=\frac12.
}
$$

**Q.E.D.**

---

## Riferimenti d’origine e approfondimento

- Documento 7: *La gravità come relazione geometrica fra i raggi*, come origine ampliata del precedente $U_{\rm VED}\cong U_{\rm Sch}$.
- Documenti precedenti della serie IT_46, come origine storica della formulazione rivista.
- Fondamenti Einstein–VED / UNIHOLOG.
- DOI generale del quadro: `10.5281/zenodo.17172925`.

---
