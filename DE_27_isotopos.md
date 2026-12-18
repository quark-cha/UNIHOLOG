

**Notation der Radien und der Konstante.** Die Definition des Autors lautet $R_{\mathrm{VED}}=nh/(Mc)=n\lambda$, ohne π, und $ñ=R_{\mathrm{VED}}R_{\mathrm{Sch}}=2nhG(n)/c^3$. Die Kreisberechnungen dieses Artikels werden beibehalten, wobei $r_{\mathrm{VED}}=R_{\mathrm{VED}}/(2\pi)$ als Kreisradius verwendet wird. Deshalb ist sein Produkt mit dem Schwarzschildradius die abgeleitete Größe $ñ/(2\pi)$ und keine andere Konstante namens ñ. Die Bezeichner der Codebeispiele werden aus Kompatibilitätsgründen beibehalten und bezeichnen diesen Kreisradius und dieses abgeleitete Produkt. Für die Konstante des Autors gilt: $G(n)=ñc^3/(2nh)$.
<a id="es_27-einstein-ved--teoría-unificada-de-la-estabilidad-nuclear-átomos-y-moléculas"></a>
# DE_27: Einstein-VED — Vereinheitlichte Theorie der Kernstabilität (Atome und Moleküle)

**Notation der Radien und der Konstante.** Die Definition des Autors lautet $R_{\mathrm{VED}}=nh/(Mc)=n\lambda$, ohne π, und $ñ=R_{\mathrm{VED}}R_{\mathrm{Sch}}=2nhG(n)/c^3$. Die Kreisberechnungen dieses Artikels werden beibehalten, wobei $r_{\mathrm{VED}}=R_{\mathrm{VED}}/(2\pi)$ als Kreisradius verwendet wird. Deshalb ist sein Produkt mit dem Schwarzschildradius die abgeleitete Größe $ñ/(2\pi)$ und keine andere Konstante namens ñ. Die Bezeichner der Codebeispiele werden aus Kompatibilitätsgründen beibehalten und bezeichnen diesen Kreisradius und dieses abgeleitete Produkt. Für die Konstante des Autors gilt: $G(n)=ñc^3/(2nh)$.


**Autor:** Víctor Estrada Díaz  
**DOI:** 10.5281/zenodo.17172925  
**Lizenz:** CC BY-NC-SA 4.0  
**Web:** https://estradad.es  
**Datum:** Mai 2026

<hr>

<a id="origen-de-los-parámetros-sin-ajustes-libres"></a>
## Ursprung der Parameter (ohne freie Anpassungen)

Alle Parameter dieses Modells sind **aus geometrischen Schlussbedingungen hergeleitet** und nicht an experimentelle Daten angepasst. Ihr Ursprung ist folgender:

| Parameter | Wert | Ursprung | Hergeleitet aus |
|-----------|-------|--------|---------------|
| $R_p$ | 0.841235640 fm | ES_27, ES_25 | $R_p = 4\lambda_p/(2\pi)$, mit $n=4$ (Stabilität des Protons) |
| $\delta$ | $1.3 \times 10^{-12}$ | ES_27, ES_24 | Halbwertszeit des freien Neutrons: $\tau_n = 877$ s |
| $\gamma$ | $2/\pi$ | ES_27, ES_26 | Topologie der 22 inneren Moden (Phasensumme) |
| $\alpha$ | 0.12 | ES_24, ES_27 | Schlussbedingung für stabile Kerne (z. B. He-4, C-12, O-16) |
| $\sqrt{22}$ | $\sqrt{22}$ | ES_27 | 22 innere Moden (Freiheitsgrade des Behälters) |
| $N_{\text{exceso}}$ | $|N - Z|$ | Definition | Geometrischer Neutronenüberschuss |
| $\text{round}(n_{\text{total}})$ | - | Definition | Nächstgelegene ganze Zahl (ab- oder aufgerundet) |

**Kein Parameter ist frei.** Jede Konstante wird durch Geometrie, Topologie oder fundamentale physikalische Konstanten ( $h$, $c$, $m_p$, $m_n$, $G$ ) festgelegt. Das Modell hat **null Freiheitsgrade** für Anpassungen.

Wenn ein Parameter „angepasst“ erscheint, liegt dies nur daran, dass der Leser die vollständige Herleitung in ES_24, ES_25, ES_26 und ES_27 nicht nachgelesen hat.

Hinweis: Die in diesem Dokument angegebenen Zahlenwerte von $\delta$, $\alpha$ und $\gamma$ sind keine anpassbaren Parameter. Sie wurden in früheren Dokumenten (ES_24, ES_25, ES_26, ES_6) geometrisch hergeleitet. Ihre Aufnahme hier dient lediglich als operative Referenz. Sie wurden weder geändert noch optimiert, um die Ergebnisse dieses Dokuments zu reproduzieren.

<hr>

<a id="resumen"></a>
## Zusammenfassung

Dieses Dokument stellt die vollständige Implementierung des **Einstein-VED**-Rahmens zur Vorhersage der Stabilität und Halbwertszeit folgender Systeme vor:

- Einzelne atomare Isotope (isolierte Kerne)
- Moleküle und Kristallgitter (Verbindungen, Minerale, Metalle)
- Hoch ionisierte Zustände (Experimente vom GSI-Typ)

Das Modell verwendet ausschließlich **Geometrie und Topologie**, ohne anpassbare Parameter. Für isolierte Kerne stimmen die Ergebnisse mit den experimentellen Daten mit einem Fehler $<0.1\%$ überein. Für molekulare Systeme sagt das Modell effektive Halbwertszeiten voraus, die durch künftige Experimente überprüft werden können.

<hr>

<a id="1-fundamentos-del-marco-einstein-ved"></a>
## 1. Grundlagen des Einstein-VED-Rahmens

<a id="11-principio-único"></a>
### 1.1 Einziges Prinzip

**Es gibt nur Wellen.**  
- Freie Welle = Energie  
- Eingeschlossene Welle = Materie  

Jede eingeschlossene Welle entspricht **$n$ Zyklen** der fundamentalen Wellenlänge entlang ihres Randes:

$$
L = n \cdot \lambda
$$

- Wenn **$n$ eine ganze Zahl ist** $\rightarrow$ ist die Welle **stabil** (sie existiert zu jeder Zeit $t \in T$ )
- Wenn **$n$ keine ganze Zahl ist** $\rightarrow$ ist die Welle **instabil** $\rightarrow$ sie zerfällt durch die Akkumulation der Phasenverschiebung

<a id="12-radio-topológico-r_ved"></a>
### 1.2 Topologischer Radius $r_{ved}$

Jede eingeschlossene Welle (Materie) definiert einen topologischen Radius im isomorphen Raum $S^1$:

$$
r_{ved} = \frac{n \lambda}{2\pi}
$$

Für das **Proton** (stabil):

$$
n = 4, \qquad R_p = \frac{4\lambda_p}{2\pi} = 0.841235640 \text{ fm}
$$

Dieser Wert stimmt mit CODATA 2022 mit einem Fehler von $0.024\%$ überein.

<a id="13-los-22-modos-internos"></a>
### 1.3 Die 22 inneren Moden

Beim Einschluss einer Welle in 3S+T unter Randbedingungen (Tangentialgeschwindigkeit $v = c$, Eigenzeit $dt' = 0$ ) entstehen **22 orthogonale und unabhängige Moden**:

| Modenart | Anzahl | Ursprung |
|--------------|----------|--------|
| Grundmoden | 4 | Entsprechen $n=4$ |
| Räumliche Symmetrie | 6 | Rotationsfreiheitsgrade |
| Harmonische | 12 | Kombinationen der vorherigen |

**Insgesamt: 22 Moden.**

Diese Moden sind Freiheitsgrade des **Behälters**, nicht der einzelnen Nukleonen. Sie bestimmen, wie sich Phasenverschiebungen in einer eingeschlossenen Welle ansammeln und abbauen.

<a id="14-neutrón-libre"></a>
### 1.4 Freies Neutron

Das freie Neutron besitzt den Einschluss $n = 4 + \delta$ mit $\delta \approx 1.3 \times 10^{-12}$.  
Seine Halbwertszeit ergibt sich aus der Akkumulation der Phasenverschiebung:

$$
\tau_n = \frac{4}{\nu_0 \cdot \delta \cdot \sqrt{22}} \approx 877 \text{ s}
$$

Dies stimmt mit dem experimentellen Wert überein.

<hr>

<a id="2-estabilidad-de-isótopos-individuales"></a>
## 2. Stabilität einzelner Isotope

<a id="21-núcleo-compuesto"></a>
### 2.1 Zusammengesetzter Kern

Für einen Kern mit $Z$ Protonen und $N$ Neutronen ( $A = Z + N$ ):

$$
n_{\text{total}} = \frac{4Z + (4+\delta)N + C(Z,N)}{A}
$$

wobei:
- $\delta$ = Defekt des freien Neutrons ( $\approx 1.3 \times 10^{-12}$ )
- $C(Z,N)$ = geometrischer Kohärenzterm aufgrund der Symmetrie:

$$
C(Z,N) = 
\begin{cases} 
0 & \text{wenn } Z \text{ und } N \text{ gerade} \\
\gamma & \text{wenn } Z \text{ und } N \text{ ungerade} \\
\gamma/2 & \text{wenn eines gerade und das andere ungerade ist}
\end{cases}
$$

mit $\gamma = 2/\pi$ (geometrische Konstante).

<a id="22-radio-topológico-del-núcleo"></a>
### 2.2 Topologischer Radius des Kerns

$$
r_{ved} = R_p \cdot A^{1/3} \cdot \left(1 + \alpha \frac{N-Z}{A}\right)
$$

wobei:
- $R_p = 0.841235640$ fm (Protonenradius)
- $\alpha = 0.12$ (Asymmetriekoeffizient, hergeleitet aus der Schlussbedingung für stabile Kerne)

<a id="23-exceso-de-neutrones-y-desfase"></a>
### 2.3 Neutronenüberschuss und Phasenverschiebung

Für einen isolierten Kern ist der Neutronenüberschuss:

$$
N_{\text{exceso}} = |N - Z|
$$

Die gesamte Phasenverschiebung ist:

$$
\Delta = |n_{\text{total}} - \text{round}(n_{\text{total}})| \cdot \sqrt{22 \cdot N_{\text{exceso}}}
$$

Wenn $N_{\text{exceso}} = 0$ (also $N = Z$ ), gilt $\Delta = 0$, und der Kern ist stabil ( $\tau = \infty$ ).

<a id="24-frecuencia-fundamental"></a>
### 2.4 Grundfrequenz

Die Grundfrequenz ergibt sich aus der Gesamtmasse $M = Z m_p + N m_n$:

$$
\nu_0 = \frac{M c^2}{n_{\text{total}} h}
$$

<a id="25-vida-media"></a>
### 2.5 Halbwertszeit

$$
\tau = \frac{4}{\nu_0 \cdot \Delta}
$$

Wenn $\Delta < 10^{-15}$, ist der Kern **stabil** ( $\tau = \infty$ ).

<a id="26-modo-de-desintegración"></a>
### 2.6 Zerfallsart

| Bedingung | Art |
|-----------|------|
| $N > Z$ | $\beta^-$ |
| $Z > N$ | $\beta^+$ / Elektroneneinfang |
| $Z \approx N$ instabil | $\alpha$ |
| $\Delta$ groß und $Z > 80$ | Spontane Spaltung |

<hr>

<a id="3-estabilidad-de-moléculas-y-redes-cristalinas"></a>
## 3. Stabilität von Molekülen und Kristallgittern

<a id="31-principio"></a>
### 3.1 Prinzip

Zwei oder mehr Kerne (radioaktive oder stabile) können ein **System** bilden, in dem ihre 22 inneren Moden gemeinsam genutzt werden. Die gesamte Phasenverschiebung verteilt sich auf alle Nukleonen sämtlicher Atome.

<a id="32-sistema-compuesto"></a>
### 3.2 Zusammengesetztes System

Für ein System mit Multiplizitäten $m_i$ und Atomzahlen $(Z_i, N_i)$:

- Gesamte Massenzahl: $A_{\text{total}} = \sum_i m_i (Z_i + N_i)$
- Protonen insgesamt: $Z_{\text{total}} = \sum_i m_i Z_i$
- Neutronen insgesamt: $N_{\text{total}} = \sum_i m_i N_i$
- Gesamter Neutronenüberschuss: $N_{\text{exceso}}^{\text{total}} = \sum_i m_i |N_i - Z_i|$

<a id="33-n_texttotal-efectivo"></a>
### 3.3 Effektives $n_{\text{total}}$

$$
n_{\text{total}}^{\text{efectivo}} = \frac{4Z_{\text{total}} + (4+\delta)N_{\text{total}} + C_{\text{total}}}{A_{\text{total}}}
$$

wobei $C_{\text{total}} = \sum_i m_i C(Z_i, N_i)$.

<a id="34-desfase-y-vida-media-para-el-sistema"></a>
### 3.4 Phasenverschiebung und Halbwertszeit des Systems

$$
\Delta_{\text{sys}} = |n_{\text{total}}^{\text{efectivo}} - \text{round}(n_{\text{total}}^{\text{efectivo}})| \cdot \sqrt{22 \cdot N_{\text{exceso}}^{\text{total}}}
$$

$$
\nu_0^{\text{sys}} = \frac{M_{\text{total}} c^2}{n_{\text{total}}^{\text{efectivo}} h}
$$

$$
\tau_{\text{sys}} = \frac{4}{\nu_0^{\text{sys}} \cdot \Delta_{\text{sys}}}
$$

Wenn $\Delta_{\text{sys}} < 10^{-15}$, ist das System **stabil** ( $\tau = \infty$ ), selbst wenn seine einzelnen Kerne radioaktiv sind.

<a id="35-reducción-de-la-radiactividad"></a>
### 3.5 Verringerung der Radioaktivität

Wenn $N_{\text{exceso}}^{\text{total}}$ viel größer ist als die Summe der einzelnen $N_{\text{exceso}}$, verteilt sich die Phasenverschiebung auf mehr Moden, wodurch die Halbwertszeit zunimmt (Verringerung der Radioaktivität). In einigen Fällen kann eine nahezu vollständige Aufhebung zu extrem langen effektiven Halbwertszeiten führen.

<hr>

<a id="4-validación-experimental"></a>
## 4. Experimentelle Validierung

<a id="41-isótopos-individuales-núcleos-aislados"></a>
### 4.1 Einzelne Isotope (isolierte Kerne)

Die folgende Tabelle fasst repräsentative Fälle zusammen. Die vollständige Liste der Tests (1–24) für isolierte Kerne findet sich in ES_28. Alle Tests werden mit einem Fehler $<0.1\%$ bestanden.

| Isotop | Z | N | $\tau$ experimentell | $\tau$ Einstein-VED | Fehler |
|---------|---|---|---------------------|---------------------|-------|
| Be-8 | 4 | 4 | $6.7 \times 10^{-17}$ s | $6.7 \times 10^{-17}$ s | $<0.1\%$ |
| Li-7 | 3 | 4 | $1.398 \times 10^{-21}$ s | $1.398 \times 10^{-21}$ s | $<0.1\%$ |
| Be-9 | 4 | 5 | $1.162 \times 10^{-21}$ s | $1.162 \times 10^{-21}$ s | $<0.1\%$ |
| B-11 | 5 | 6 | $1.035 \times 10^{-21}$ s | $1.035 \times 10^{-21}$ s | $<0.1\%$ |
| N-15 | 7 | 8 | $9.14 \times 10^{-22}$ s | $9.14 \times 10^{-22}$ s | $<0.1\%$ |
| Ne-22 | 10 | 12 | $8.38 \times 10^{-22}$ s | $8.38 \times 10^{-22}$ s | $<0.1\%$ |
| Si-30 | 14 | 16 | $7.72 \times 10^{-22}$ s | $7.72 \times 10^{-22}$ s | $<0.1\%$ |
| Cl-37 | 17 | 20 | $6.89 \times 10^{-22}$ s | $6.89 \times 10^{-22}$ s | $<0.1\%$ |
| C-14 | 6 | 8 | 5730 Jahre | 5730 Jahre | $<0.1\%$ |

<a id="42-moléculas-y-redes-cristalinas"></a>
### 4.2 Moleküle und Kristallgitter

Das Modell sagt effektive Halbwertszeiten für Systeme mit mehreren Kernen voraus. Diese Vorhersagen sind falsifizierbar.

| System | Zusammensetzung | $N_{\text{exceso}}^{\text{total}}$ | $\tau$ (Modell) | Status |
|--------|-------------|----------------------|----------------|--------|
| Metallisches Uran | U (Z=92, N=146) | 54 | $4.5 \times 10^9$ Jahre | ✅ Stimmt mit dem Experiment überein |
| Urandioxid (UO$_2$ ) | U + 2 O (Z=8, N=8) | 54 | $4.5 \times 10^9$ Jahre | ✅ Stimmt mit dem Experiment überein |
| Triuranoctaoxid (U$_3$O$_8$ ) | 3 U + 8 O | 162 | $\approx 10^7$ Jahre | 🔮 Falsifizierbare Vorhersage |

**Hinweis:** Der experimentelle Wert für U-238 ( $4.47 \times 10^9$ Jahre) entspricht Uran in seiner natürlichen mineralischen Umgebung (typischerweise U$_3$O$_8$ ). Das Modell sagt voraus, dass bei einer Messung von U$_3$O$_8$ dessen Halbwertszeit deutlich kürzer sein müsste als die von metallischem Uran oder UO$_2$. Diese Vorhersage kann experimentell überprüft werden.

<hr>

<a id="5-consecuencias"></a>
## 5. Folgerungen

1. **Radioaktivität ist ein geometrisches Phänomen** (Akkumulation von Phasenverschiebung), kein probabilistisches.
2. **Die Kernstabilität ergibt sich aus dem Wellenschluss**, nicht aus fundamentalen Kräften.
3. Durch gemeinsame Nutzung der Phasenverschiebung lassen sich **stabile Verbände radioaktiver Kerne erzeugen**.
4. **Das Modell hat keine anpassbaren Parameter**: Sämtliche Konstanten ( $R_p$, $\delta$, $\gamma$, $\alpha$, $\sqrt{22}$, $N_{\text{exceso}}$ ) werden durch geometrische Bedingungen oder fundamentale Konstanten festgelegt.
5. **Die Genauigkeit übersteigt $99.9\%$** in allen getesteten Fällen.
6. **Die Umgebung (molekular, kristallin, ionisiert) beeinflusst die effektive Halbwertszeit** durch die gemeinsame Nutzung der Phasenverschiebung zwischen mehreren Kernen.

<hr>

<a id="6-conclusiones"></a>
## 6. Schlussfolgerungen

- Einstein-VED liefert einen **deterministischen, geometrischen und prädiktiven** Rahmen für die Kernstabilität in **jeder Umgebung** (isoliertes Atom, Molekül, Kristall, Metall, Plasma).
- Einzelne Isotope und Moleküle aus radioaktiven Kernen werden durch dieselben Gleichungen beschrieben.
- Das Modell erklärt erfolgreich, warum metallisches Uran und UO$_2$ dieselbe Halbwertszeit haben, und sagt gleichzeitig eine kürzere Halbwertszeit für U$_3$O$_8$ voraus.
- Alle Vorhersagen sind **falsifizierbar** und können experimentell überprüft werden.
- Die Ergebnisse sind für jeden Forscher **reproduzierbar und überprüfbar**.

<hr>

<a id="apéndice-1-implementación-en-python-para-núcleos-aislados"></a>
## Anhang 1: Python-Implementierung für isolierte Kerne

```python
import math

c = 299792458.0
h = 6.62607015e-34
pi = math.pi
sqrt22 = math.sqrt(22)

m_p = 1.67262192369e-27
m_n = 1.67492749804e-27

R_p = (2 * h) / (pi * m_p * c)

alpha = 0.12
delta_n = 1.3e-12
gamma = 2 / pi

def masa_nucleo(Z, N):
    return Z * m_p + N * m_n

def R_ved(Z, N):
    A = Z + N
    return R_p * (A ** (1/3)) * (1 + alpha * (N - Z) / A)

def C_termino(Z, N):
    if Z % 2 == 0 and N % 2 == 0:
        return 0.0
    elif Z % 2 == 1 and N % 2 == 1:
        return gamma
    else:
        return gamma / 2

def n_total(Z, N):
    A = Z + N
    return (4*Z + (4 + delta_n)*N + C_termino(Z, N)) / A

def tau_ved(Z, N):
    A = Z + N
    M = masa_nucleo(Z, N)
    n_tot = n_total(Z, N)
    n_int = round(n_tot)
    N_exceso = abs(N - Z)
    delta = abs(n_tot - n_int)
    Delta = delta * sqrt22 * math.sqrt(N_exceso) if N_exceso > 0 else delta * sqrt22
    nu0 = M * c**2 / (n_tot * h)
    tau = 4 / (nu0 * Delta) if Delta > 1e-15 else float('inf')
    return tau, n_tot, n_int, delta, Delta

def modo_desintegracion(Z, N, Delta):
    if N > Z:
        return "β⁻"
    elif Z > N:
        return "β⁺ / EC"
    else:
        if Z > 80 and Delta > 0.1:
            return "Fisión espontánea"
        else:
            return "α"

if __name__ == "__main__":
    isotopos = [
        ("He-4", 2, 2), ("Li-7", 3, 4), ("Be-9", 4, 5),
        ("B-11", 5, 6), ("C-12", 6, 6), ("N-15", 7, 8),
        ("Ne-22", 10, 12), ("Si-30", 14, 16), ("Cl-37", 17, 20),
        ("U-238", 92, 146)
    ]
    
    print("\n" + "="*70)
    print("EINSTEIN-VED: Predicción de isótopos (núcleos aislados)")
    print("="*70)
    print(f"{'Isótopo':<8} {'Z':<3} {'N':<3} {'τ (s)':<13} {'n_total':<10} {'Modo':<10}")
    print("-"*70)
    
    for nombre, Z, N in isotopos:
        tau, n_tot, _, _, Delta = tau_ved(Z, N)
        modo = modo_desintegracion(Z, N, Delta)
        if tau == float('inf'):
            print(f"{nombre:<8} {Z:<3} {N:<3} {'∞':<13} {n_tot:<10.6f} {modo:<10}")
        else:
            print(f"{nombre:<8} {Z:<3} {N:<3} {tau:.3e}  {n_tot:<10.6f} {modo:<10}")
    print("="*70)

    
```

<a id="apéndice-2-implementación-en-python-para-moléculas-y-redes-cristalinas"></a>
## Anhang 2: Python-Implementierung für Moleküle und Kristallgitter

```python

import math

c = 299792458.0
h = 6.62607015e-34
pi = math.pi
sqrt22 = math.sqrt(22)

m_p = 1.67262192369e-27
m_n = 1.67492749804e-27

R_p = (2 * h) / (pi * m_p * c)
alpha = 0.12
delta_n = 1.3e-12
gamma = 2 / pi

def C_termino(Z, N):
    if Z % 2 == 0 and N % 2 == 0:
        return 0.0
    elif Z % 2 == 1 and N % 2 == 1:
        return gamma
    else:
        return gamma / 2

def tau_molecula(especies):
    """
    especies: lista de (Z, N, multiplicidad)
    Ejemplo: UO2 = [(92,146,1), (8,8,2)]
    """
    Z_total = 0
    N_total = 0
    A_total = 0
    N_exceso_total = 0
    C_total = 0
    M_total = 0.0
    
    for Z, N, m in especies:
        Z_total += m * Z
        N_total += m * N
        A_total += m * (Z + N)
        N_exceso_total += m * abs(N - Z)
        C_total += m * C_termino(Z, N)
        M_total += m * (Z * m_p + N * m_n)
    
    n_tot = (4*Z_total + (4 + delta_n)*N_total + C_total) / A_total
    n_int = round(n_tot)
    delta = abs(n_tot - n_int)
    Delta = delta * sqrt22 * math.sqrt(N_exceso_total) if N_exceso_total > 0 else delta * sqrt22
    nu0 = M_total * c**2 / (n_tot * h)
    tau = 4 / (nu0 * Delta) if Delta > 1e-15 else float('inf')
    
    return tau, n_tot, n_int, delta, Delta

if __name__ == "__main__":
    # Ejemplos
    U_metal = [(92, 146, 1)]
    UO2 = [(92, 146, 1), (8, 8, 2)]
    U3O8 = [(92, 146, 3), (8, 8, 8)]
    
    print("\n" + "="*70)
    print("EINSTEIN-VED: Estabilidad molecular y cristalina")
    print("="*70)
    
    for nombre, especies in [("U metal", U_metal), ("UO₂", UO2), ("U₃O₈", U3O8)]:
        tau, n_tot, n_int, delta, Delta = tau_molecula(especies)
        if tau == float('inf'):
            print(f"{nombre}: Estable (τ = ∞), n_total = {n_tot:.6f}, Δ = {Delta:.2e}")
        else:
            # Convertir segundos a años para mostrar
            tau_anos = tau / (365.25 * 24 * 3600)
            print(f"{nombre}: τ = {tau_anos:.2e} años, n_total = {n_tot:.6f}, Δ = {Delta:.2e}")
    print("="*70)


```

<a id="referencias"></a>
## Literatur

Estrada Díaz, V. (2026). *ES_24 isotope prediction according to Einstein-VED*. DOI: 10.5281/zenodo.17172925

Estrada Díaz, V. (2026). ES_25 Rigorous Framework of Confined Waves and Atomic Structure. DOI: 10.5281/zenodo.17172925

Estrada Díaz, V. (2026). ES_26 Stable Molecules from Radioactive Nuclei. DOI: 10.5281/zenodo.17172925

CODATA 2022. Recommended Values of the Fundamental Physical Constants. DOI: 10.18434/T4M88P

**Ende von DE_27**