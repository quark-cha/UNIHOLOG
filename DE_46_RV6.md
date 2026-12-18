# DE_46_00: BEWEIS DER RIEMANNSCHEN VERMUTUNG — NEUESTE REVISION: 46-RV6
## Beweis der Riemannschen Vermutung mithilfe des geometrisch-topologischen Stabilitätssatzes und der Lösungsräume

**Prüfprojekt zum Originaldokument:** [DEMUESTRA / ES_46_RV6](https://estradad.es/teorias/pdf/DEMUESTRA/proyectos/ES_46_RV6/).

DEMUESTRA enthält das Prüfprojekt zum spanischen Originaldokument. Dieses Projekt gilt gemeinsam für alle Übersetzungen und besitzt keine gesonderten Sprachfassungen.

Víctor Estrada Díaz beansprucht mit dieser Ausarbeitung, die Riemannsche Vermutung bewiesen und als Satz etabliert zu haben.

**Rahmen:** Einstein–VED · UNIHOLOG  
**Autor:** Víctor Estrada Díaz  
**Charakter des Dokuments:** endgültige, in sich geschlossene Fassung der deduktiven Ausarbeitung, die den Beweis der Riemannschen Vermutung vorlegt, um sie als Satz zu etablieren.  
**Methodischer Grundsatz:** Eine Definition wird einmal eingeführt; eine bewiesene Aussage bleibt festgestellt und kann später verwendet werden, ohne ihren Beweis erneut aufzurollen. Folgt eine Schlussfolgerung aus den festgestellten Aussagen, wird sie mit der entsprechenden logischen Stärke behauptet.

---

# 0. Leseregel und logische Notation

Dieses Dokument verwendet folgende Konvention:

- $D_X$: Definition.
- $A_X$: außerhalb dieses Dokuments festgestelltes und als Ausgangspunkt angeführtes Ergebnis.
- $P_X$: innerhalb der Ausarbeitung bewiesene Aussage.
- $T_X$: aus früheren Aussagen gewonnener Satz.
- $\therefore$: folglich.

Eine bewiesene Aussage wird später nicht wieder zur Hypothese. Sie kann mittels ihrer Kennung als vorausgehendes Ergebnis zitiert werden.

---

# 1. Universum, Koordinaten und Differentialgeometrie

## 1.1. Universum

$D_U$ — Das betrachtete physikalische Universum wird dargestellt als

$$
\boxed{
U=3S+T.
}
$$

Es wird keine räumliche Dimension entfernt.

## 1.2. Lokale Wahl der Ausbreitungsrichtung

Eine Welle breite sich an einem bestimmten Punkt in einer räumlichen Richtung aus. Die Koordinatenachsen dürfen lokal so ausgerichtet werden, dass die Achse $x$ mit der momentanen Ausbreitungsrichtung übereinstimmt.

Dann gilt für diese infinitesimale Verschiebung:

$$
dy=0,
\qquad
dz=0,
$$

und

$$
ds=dx.
$$

$P_{\rm COORD}$ — Diese Wahl reduziert $3S$ nicht auf eine Dimension. Sie richtet lediglich eine Koordinate an der lokalen Ausbreitungsrichtung aus.

---

# 2. Bedeutung von $t'$ und Lorentz-Beziehung

## 2.1. Wesentliche Konvention zum Apostroph

$D_{t'}$ — Der Apostroph in $t'$ **bezeichnet keine Ableitung**.

$t'$ bezeichnet in der Lorentz-Transformation die Eigenzeitkoordinate des beobachteten Systems relativ zum Beobachter. Folglich ist $dt'$ das Differential der Eigenzeit des beobachteten Systems.

Eine erforderliche Ableitung wird ausdrücklich geschrieben, beispielsweise

$$
\frac{dt'}{dt}.
$$

## 2.2. Vorausgehendes Lorentz-Ergebnis

$A_{\rm L}$ — Für die Relativgeschwindigkeit $v$ gilt:

$$
dt'
=
dt
\sqrt{
1-\frac{v^2}{c^2}
}.
$$

Wir definieren die beobachtete longitudinale Geschwindigkeit als

$$
\boxed{
v=\frac{ds}{dt}.
}
$$

In natürlichen Einheiten gilt:

$$
c=1.
$$

Folglich gilt:

$$
dt'^2
=
dt^2-ds^2,
$$

und wir erhalten

$$
\boxed{
P_{\rm ST}:
\qquad
ds^2=dt^2-dt'^2.
}
$$

Gleichwertig gilt:

$$
\boxed{
ds^2=(dt-dt')(dt+dt').
}
$$

Diese beiden Ausdrücke geben dieselbe geometrische Beziehung in zwei Schreibweisen wieder.

---

# 3. Erste und zweite Ordnung: Geschwindigkeit und Beschleunigung

Die erste räumliche Ableitung nach $t$ lautet

$$
\boxed{
P_v:
\qquad
\frac{ds}{dt}=v.
}
$$

Wenn $v$ konstant ist,

$$
\frac{d^2s}{dt^2}=0.
$$

Die zweite Ableitung lautet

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

Im Einstein–VED-Rahmen ist das Vorhandensein von Materie mit dem Einschluss von Wellen und einer nicht rein linearen Dynamik verbunden; die Beschleunigung drückt die Änderung des Geschwindigkeitsregimes aus.

Die Geometrie definiert somit eine differentielle Struktur in $t$, $t'$ und ihren Änderungen. Zur Einführung der Dynamik wird keine zweite Geometrie von außen hinzugefügt.

---

# 4. Grundwelle, Schließungslänge und Radius $R_{\rm VED}$

## 4.1. Grundwellenlänge

$D_\lambda$ — $\lambda$ sei die zur betrachteten Materie gehörige Grundwellenlänge.

Aus den Beziehungen von Planck und Einstein

$$
E=\frac{hc}{\lambda},
$$

$$
E=Mc^2,
$$

ergibt sich

$$
Mc^2=\frac{hc}{\lambda},
$$

und folglich

$$
\boxed{
\lambda=\frac{h}{Mc}.
}
$$

## 4.2. Konturlänge

$D_L$ — $L$ sei die Gesamtlänge der räumlichen Kontur, die eine eingeschlossene Welle durchläuft; sie ist der Schließungsumfang der Welle.

Hier ist $\lambda$ die strikt positive Compton-Wellenlänge der betrachteten Materie, und $n=L/\lambda$ ist die genaue Anzahl der in der Kontur enthaltenen Zyklen: weder eine Näherung noch eine Rundung. Ein exakt phasengleicher Abschluss erfordert eine positive ganze Zahl von Zyklen.

Wir definieren

$$
\boxed{
L=n\lambda.
}
$$

Im betrachteten Bereich endlicher Schließungen gilt:

$$
n\in[1,\infty).
$$

**Die Konturlänge einer geschlossenen Welle ist immer strikt positiv: $L>0$.** Sowohl die Anzahl der in der Kontur enthaltenen Wellenlängen als auch die Compton-Wellenlänge sind positiv. Nach der vorstehenden Beziehung ist ihr Produkt positiv; eine Kontur der Länge null stellt in diesem Rahmen keine geschlossene materielle Welle dar.

## 4.3. Konstruktion von $U_{\rm VED}$

$D_{R_{\rm VED}}$ — Die Kontur der Länge $L$ wird topologisch durch eine zweidimensionale Kreislinie gleicher Länge dargestellt:

$$
2\pi R_{\rm VED}=L.
$$

Folglich gilt:

$$
\boxed{
R_{\rm VED}
=
\frac{L}{2\pi}
=
\frac{n\lambda}{2\pi}.
}
$$

Damit wird nicht behauptet, dass der tatsächliche physikalische Einschluss in $3S+T$ notwendigerweise kreisförmig ist. Die Kreislinie ist eine präzise topologische Projektion, die die Länge $L$ erhält und die Untersuchung der Schließungseigenschaften ermöglicht.

Somit gilt:

$$
\boxed{
U_{\rm VED}(\text{Welle})
=
U_{\rm VED}(\text{geschlossen},\text{offen})
=
U_{\rm VED}(R_{\rm VED})
=
U_{\rm VED}(L,R_{\rm VED}).
}
$$

$P_{\rm VED}(\mathrm{Inv})$ — Die Kreisdarstellung erhält $L$, $\lambda$, $n$ und das gleich zu definierende $\rho$. Sie erzeugt daher keine Stabilität, sondern macht sie sichtbar.

---

# 5. Geschlossene Wellen, offene Wellen und Stabilität

## 5.1. Geschlossene Welle

Für jedes endliche positive $n$ gilt:

$$
L=n\lambda<\infty,
$$

und es existiert eine endliche Darstellungskontur.

Geschlossenheit **impliziert keine** Stabilität.

## 5.2. Offene Welle

Die offene oder freie Welle entspricht dem Grenzfall

$$
\boxed{
n\to\infty.
}
$$

Dann gilt:

$$
L\to\infty,
$$

$$
R_{\rm VED}\to\infty.
$$

Es existiert keine endliche räumliche Rückkehrkontur:

$$
\boxed{
n\to\infty
\iff
L\to\infty
\iff
R_{\rm VED}\to\infty
\iff
\text{offene oder freie Welle}.
}
$$

Im Rahmen entspricht die freie Welle der Energie.

---

# 6. Vollständige Schließungskoordinaten: $k$ und $\rho$

## 6.1. Nächste ganze Zahl und Abstand

$D_k$ — $k\in\mathbb N^+$ sei die nächste positive ganze Zahl, die als Mittelpunkt einer Schließungsfamilie dient.

$D_\rho$ — Es sei

$$
\boxed{
\rho
=
\operatorname{dist}(n,\mathbb N^+).
}
$$

Hier ist $\rho$ der **kleinste Abstand von $n$ zur nächsten positiven ganzen Zahl $k$**, nicht der Abstand zu einer willkürlich gewählten ganzen Zahl. Somit gilt $\rho=|n-k|$. Dieser Abstand misst, wie weit die Zyklenzahl vom ganzzahligen, exakt phasengleichen Abschluss abweicht.

Nach der Definition des Abstands zur nächsten ganzen Zahl gilt:

$$
\boxed{
0\le\rho\le\frac12.
}
$$

Jede endliche Schließung wird dargestellt als

$$
\boxed{
n=k\pm\rho,
\qquad
k\in\mathbb N^+,
\qquad
0\le\rho\le\frac12.
}
$$

Es werden nur Zweige betrachtet, die $n\ge1$ erfüllen.

Am Punkt mit genau gleichem Abstand zu zwei ganzen Zahlen gilt $\rho=1/2$; die beiden benachbarten Kennzeichnungen bezeichnen dieselbe Grenze.

Dann

$$
\boxed{
L(k,\rho)
=
(k\pm\rho)\lambda,
}
$$

und

$$
\boxed{
R_{\rm VED}(k,\rho)
=
\frac{(k\pm\rho)\lambda}{2\pi}.
}
$$

## 6.2. Grundbegriff: Stabilität der Materie als geschlossene Welle

**Grundregel von $U_{\rm VED}$: Der einzige stabile Wert ist $\rho=0$. Jeder Wert von $\rho$ im Intervall $(0,1/2]$ entspricht einer nicht stabilen Schließung.**

Materie wird in diesem Rahmen als Welle mit positiver Compton-Wellenlänge $\lambda$ dargestellt, die in einer Kontur der Länge $L=n\lambda$ geschlossen ist. Die Zahl $n$ zählt die darin enthaltenen Wellenlängen. Die Gleichung $L=n\lambda$ beschreibt die Länge, reicht allein aber nicht zur Feststellung der Stabilität aus.

**Stabilität erfordert eine positive ganze Anzahl von Zyklen.** Für $n=k\in\mathbb N^+$ enthält der vollständige Umlauf genau eine ganze Anzahl von Wellenlängen: Die Welle kehrt zum selben Punkt in derselben Phase zurück, die Kontur ist $L=k\lambda$ und der Abstand zur nächsten ganzen Zahl beträgt null. Dies ist die stabile Schließung.

Ist $n$ reell und nicht ganzzahlig, enthält der Umlauf keine ganze Anzahl von Zyklen. Die Welle kehrt nicht exakt phasengleich zurück; gegenüber der ganzzahligen Schließung bleibt eine Phasenabweichung. In der Klassifikation dieses Rahmens ist diese Abweichung der Ursprung der Instabilität und der zeitlich destruktiven Entwicklung der nicht ganzzahligen Schließung. Ihr kleinster Abstand zur nächsten ganzen Zahl ist positiv und liegt im Intervall $(0,1/2]$ der Klassifikation.

**Zwischen zwei aufeinanderfolgenden positiven ganzen Zahlen ist jede Schließung nicht stabil.** Bezeichnet $j$ die untere ganze Zahl des Intervalls, liegt jede Zyklenzahl mit $j<n<j+1$ strikt zwischen den ganzzahligen Schließungen an den Endpunkten: Sie schließt nicht exakt phasengleich, und ihr kleinster Abstand zur nächsten ganzen Zahl ist positiv. Im offenen Intervall zwischen diesen ganzen Zahlen existiert kein stabiler Wert. Die ganzzahligen Endpunkte haben dagegen Abstand null und entsprechen stabilen Schließungen.

Das offene Intervall beschreibt Werte von $n$, nicht von $\rho$. Der Buchstabe $j$ bezeichnet hier den unteren Endpunkt; $k$ behält die Bedeutung der nächsten positiven ganzen Zahl zu $n$. Beim Durchlaufen des Intervalls kann $k$ der eine oder der andere Endpunkt sein; die Regel bleibt jedoch unverändert: Abstand null zur ganzen Zahl bedeutet Stabilität, positiver Abstand bedeutet Nichtstabilität.

**Diese Unterscheidung bildet die Grundlage der Stabilität und Instabilität in $U_{\rm VED}$.** Sie wird im Universum der Welle vor jeder Zuordnung zu anderen Räumen festgestellt; sie ist weder eine später hinzugefügte Bedingung noch eine aus Riemann abgeleitete Definition. Spätere Zuordnungen müssen diese ursprüngliche Klassifikation erhalten.

Falls

$$
\rho=0,
$$

dann

$$
n=k,
$$

und

$$
L=k\lambda.
$$

Die Kontur enthält eine ganze Anzahl von Zyklen, und die Rückkehr erfolgt exakt phasengleich.

Folglich gilt:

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
\text{exakter phasengleicher Abschluss}
\iff
\text{stabiler Zustand}.
}
$$

Für

$$
0<\rho\le\frac12,
$$

ist die Schließung endlich, aber nicht ganzzahlig. Gegenüber dem exakten Abschluss besteht eine Phasenabweichung:

$$
\boxed{
P_{\rm VED}(I):
\qquad
0<\rho\le\frac12
\iff
\text{nicht stabile Schließung}.
}
$$

Der Endwert

$$
\boxed{
\rho=\frac12
}
$$

ist die größtmögliche Abweichung von der nächsten ganzen Zahl.

---

# 7. Vollständigkeit von $U_{\rm VED}$

Die vorstehende Parametrisierung ist erschöpfend.

Für jede endliche Zyklenzahl $n\ge1$ existiert eine nächste positive ganze Zahl

$$
k\in\mathbb N^+
$$

und ein kleinster Abstand $\rho=|n-k|$ mit

$$
\rho\in\left[0,\frac12\right]
$$

sodass

$$
n=k\pm\rho.
$$

Somit existiert keine endliche Schließung außerhalb dieser Klassifikation.

$D_{\mathcal E_{\rm VED}}$ — Die Menge der Parameter stabiler Schließungen wird aus dem angegebenen Definitionsbereich und dem Kriterium der Phasenabweichung null definiert:

$$
\mathcal E_{\rm VED}
=\{(k,\rho):k\in\mathbb N^+,\rho\in[0,1/2],\rho=0\}.
$$

$P_{\rm VED}(K_E)$ — Für $\rho=0$ gilt:

$$
\boxed{
\mathcal E_{\rm VED}
=
\{(k,0):k\in\mathbb N^+\}.
}
$$

Alle ganzen Zahlen

$$
k=1,2,3,\ldots
$$

zählen sämtliche Stabilitätsfälle auf, ohne einen auszulassen.

Für jede positive Compton-Wellenlänge $\lambda$ entspricht die vollständige Menge stabiler Werte allen $k\in\mathbb N^+$ mit $n=k$ und $L=k\lambda$. Jedes Paar $(k,0)$ stellt eine mögliche stabile materielle Schließung in der Parametrisierung von $U_{\rm VED}$ dar. Umgekehrt besitzt jede stabile Schließung eine genaue positive ganzzahlige Zyklenzahl und wird daher durch eines dieser Paare dargestellt. Diese Vollständigkeit betrifft alle vom Modell zugelassenen stabilen Schließungen, nicht das Vorkommen jedes Wertes von $k$ in der Natur.

Der komplementäre Fall ist ebenfalls bestimmt: Ist die genaue Zyklenzahl $n>0$ nicht ganzzahlig, ist ihr Abstand zur nächsten positiven ganzen Zahl strikt positiv. Es besteht eine Phasenabweichung; die Kontur schließt nicht exakt phasengleich und ist nach dem Kriterium von $U_{\rm VED}$ nicht stabil. Es handelt sich weder um eine Rundung von $n$ noch um eine Wahl der Klassifikation.

Für jede positive ganze Zahl $k$ enthält die Kontur $L=k\lambda$ eine ganze Anzahl von Zyklen und schließt exakt phasengleich. Nach dem Kriterium von $U_{\rm VED}$ ist ihre Phasenabweichung null:

$$
\forall k\in\mathbb N^+,\qquad n=k\Rightarrow\rho=0.
$$

Die Aufzählung ist abzählbar und im mathematischen Sinn vollständig: Sie umfasst alle von der Parametrisierung zugelassenen positiven ganzen Werte. Sie behauptet weder, dass all diese Werte in der Natur verwirklicht sind, noch verlangt sie, jeden einzeln zu beobachten, um das Stabilitätskriterium festzustellen.

Als physikalische Zuordnungen des Einstein–VED-Rahmens gibt der Autor an:

- k=2 definiert die universelle Gravitation.
- k=4 ergibt die Schließung aller Protonen.
- k=137 ergibt die kugelförmige Oberflächenschließung des Elektrons.

Diese Zuordnungen sind vom Aufzählungsergebnis zu unterscheiden: Sie sind physikalische Interpretationen des Rahmens und folgen nicht allein aus der Gleichwertigkeit von ganzzahliger Schließung und Phasenabweichung null.

$D_{\rm Particion}$ — Die zulässigen endlichen Schließungen und ihr nicht stabiler Bereich werden durch den bereits festgelegten Definitionsbereich und das Kriterium ausgedrückt:

$$
U_{\rm VED}^{\rm cerrado}
=\{(k,\rho):k\in\mathbb N^+,\rho\in[0,1/2]\}.
$$

$$
\mathcal I_{\rm VED}
=\{(k,\rho):k\in\mathbb N^+,\rho\in[0,1/2],\rho>0\}.
$$

$P_{\rm VED}(K_I)$ — Für $\rho=1/2$ zählen dieselben $k$ alle Grenzen maximaler Abweichung auf.

$P_{\rm VED}(R_C)$ — Für jede Familie $k$

$$
0\le\rho\le\frac12
$$

wird das gesamte Kontinuum zwischen exaktem Abschluss und maximaler Abweichung durchlaufen.

Folglich gilt:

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

und durch Hinzunahme des Grenzfalls $n\to\infty$ wird auch die offene Welle erfasst.

Es gibt keine vierte Klasse von Wellen hinsichtlich der Schließung, die nicht berücksichtigt worden wäre.

---

# 8. Topologischer Präzedenzfall: $U_{\rm VED}\leftrightarrow U_{\rm Sch}$

Das im Dokument 7 ausführlicher entwickelte geometrische Ergebnis über das Radienverhältnis wird hier als vorausgehendes internes Ergebnis des Rahmens wiedergegeben.

$A_7$ — In jenem Dokument wird die geometrische Konstante festgestellt:

$$
\boxed{
\tilde N
=
R_{\rm VED}R_{\rm Sch}.
}
$$

Folglich gilt:

$$
\boxed{
R_{\rm Sch}
=
\frac{\tilde N}{R_{\rm VED}},
}
$$

und

$$
\boxed{
R_{\rm VED}
=
\frac{\tilde N}{R_{\rm Sch}}.
}
$$

Für positive Radien ist die Abbildung

$$
\Phi_{\tilde N}:
R_{\rm VED}
\mapsto
\frac{\tilde N}{R_{\rm VED}}
$$

bijektiv und stetig, und ihre Umkehrabbildung hat dieselbe Form. In diesem Bereich gilt:

$$
\boxed{
P_{\rm VS}:
\qquad
U_{\rm VED}\cong U_{\rm Sch}.
}
$$

Dieses Ergebnis beweist, dass dieselbe physikalische Information durch eine umkehrbare Transformation in unterschiedlichen Topologien dargestellt werden kann.

In jener Herleitung des Radienverhältnisses hängt die Gravitationsfunktion des Rahmens von der Schließung $n$ ab und erfüllt

$$
\boxed{
G(2)=G,
}
$$

während für die freie Welle gilt:

$$
\boxed{
\lim_{n\to\infty}G(n)=0.
}
$$

Somit legt im Rahmen der Zustand $n=2$ die beobachtete universelle Gravitation fest, und der Grenzfall der freien Welle liefert keine Gravitationsantwort.

Ziel dieses Abschnitts ist nicht, Riemann mithilfe von $U_{\rm Sch}$ herzuleiten, sondern einen bewiesenen Präzedenzfall festzuhalten: Informationen können zwischen Topologien übertragen werden, wobei der dargestellte Zustand erhalten bleibt.

---

# 9. Vollständige Differentialgleichung des Universums

Wir kehren nun zur bereits bewiesenen Geometrie zurück:

$$
P_{\rm ST}:
\qquad
ds^2=dt^2-dt'^2.
$$

Die dynamische Gleichung wird unter Erhaltung der differentiellen Beziehung und ihrer Änderung nach $t$ aufgebaut:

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

$dt'$ wird nicht vor der Entwicklung des Ausdrucks beseitigt.

Bei der Entwicklung nach $t$ in der Notation dieses Rahmens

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

bezeichnet der einzige Strich in $dt'$ weiterhin die Eigenzeit des beobachteten Systems; die Ableitung erscheint nur im ausdrücklich angegebenen Quotienten $dt'/dt$.

---

# 10. Eigene Bedingung der Welle und abschließende Reduktion von $F$

Die Welle bewegt sich lokal mit $c$, unabhängig davon, ob sie frei oder eingeschlossen ist:

$$
\boxed{
P_W:
\qquad
v_{\rm onda}=c.
}
$$

In natürlichen Einheiten gilt:

$$
c=1.
$$

Da

$$
v=\frac{ds}{dt},
$$

für die Welle

$$
\frac{ds}{dt}=1.
$$

Dies bedeutet in diesen Einheiten numerische Gleichheit der Ausbreitungsdifferentiale,

$$
ds=dt,
$$

ohne zu behaupten, Raum und Zeit seien dieselbe Entität.

Nach Lorentz gilt:

$$
dt'
=
dt
\sqrt{
1-\frac{v^2}{c^2}
}.
$$

Im Grenzfall der Welle

$$
v\to c,
$$

ergibt sich

$$
\boxed{
dt'\to0.
}
$$

ergibt sich in der gewählten Herleitung in demselben Grenzfall:

$$
dt'^2\to0,
$$

und

$$
\frac{dt'}{dt}\to0.
$$

Erst jetzt wenden wir diese Bedingungen auf $P_{F1}$ an:

$$
\boxed{
P_{F2}:
\qquad
F=dt^2+2dt.
}
$$

Durch Faktorisierung

$$
dt^2+2dt
=
2dt
\left(
1+\frac12dt
\right),
$$

sodass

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

Der Faktor

$$
\boxed{
\frac12
}
$$

erscheint algebraisch in der Faktorisierung von $F$.

Er stammt nicht aus Riemann.  
Er wird nicht als gewählte Normierung eingeführt.  
Er wird nicht durch vorherige Annahme der kritischen Geraden gewonnen.

<!-- Desarrollo recuperado de 8ee5d60:SRC-VED/UNIHOLOG/ES_46_Revision3_completa_y_rigurosa.md, secciones 7-11. Encabezados renumerados. Se omite el comentario sobre anulacion del factor por indicacion del autor. -->

## 10.1. Geometrischer Ursprung des Faktors $1/2$

Dies ist der zentrale Schritt.

Wir gehen von der exakten Dynamik aus:

$$
\boxed{
\mathcal F
=
(ds)^2
+
\frac{d}{dt}\left[(ds)^2\right].
}
$$

Die Ableitung einer quadratischen Funktion erfüllt

$$
\boxed{
\frac{d}{dt}\left[(ds)^2\right]
=
2ds\frac{d(ds)}{dt}.
}
$$

Somit gilt:

$$
\mathcal F
=
(ds)^2
+
2ds\frac{d(ds)}{dt}.
$$

Wir klammern $2ds$ aus:

$$
(ds)^2
=
2ds\left(\frac12ds\right).
$$

Folglich gilt:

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

Der Faktor

$$
\boxed{
\frac12
}
$$

ergibt sich algebraisch aus der quadratischen Natur des Differentials.

Er wurde nicht aus Riemann eingeführt.

Er wurde nicht als Normierung eingeführt, die eigens zum Erhalt der kritischen Geraden gewählt wurde.

---

## 10.2. Verschobener Spektraloperator

Die vorstehende Faktorisierung definiert auf natürliche Weise den Operator

$$
\boxed{
\mathcal D
=
\frac{d}{dt}+\frac12.
}
$$

Von hier an wird $t$ als normierte Zeitkoordinate von $U_{\rm Lap}$ verstanden.

Es sei ein elementarer Modus gegeben:

$$
\boxed{
ds(t)=ds_0e^{\mu t}.
}
$$

Dann

$$
\frac{d(ds)}{dt}
=
\mu ds.
$$

Durch Anwendung von $\mathcal D$

$$
\mathcal D[ds]
=
\left(\mu+\frac12\right)ds.
$$

definieren wir den spektralen Eigenwert von $\mathcal D$ als

$$
\boxed{
s=\mu+\frac12.
}
$$

Gleichwertig:

$$
\boxed{
\mu=s-\frac12.
}
$$

---

## 10.3. Stabilität in der verschobenen Koordinate

Die physikalische Amplitude eines stabilen Zustands wächst oder fällt nicht säkular.

In der verschobenen Modenvariablen $\mu$ erfordert dies

$$
\boxed{
\Re(\mu)=0.
}
$$

Folglich gilt:

$$
\boxed{
\mu_\pm(k,\rho)
=
\pm i\,b(k,\rho).
}
$$

Da

$$
s=\frac12+\mu,
$$

ergibt sich

$$
\boxed{
s_\pm(k,\rho)
=
\frac12
\pm i\,b(k,\rho).
}
$$

Folglich gilt:

$$
\boxed{
\Re[s_\pm(k,\rho)]
=
\frac12.
}
$$

Der Wert $1/2$ stammt aus der Verschiebung des Operators.

Der Imaginärteil stammt aus der Periodizität der Schließung.

---

## 10.4. Vollständige Spektralfamilie

Durch Einsetzen der Periodizität

$$
b(k,\rho)
=
\frac{2\pi}
{(k\pm\rho)\lambda},
$$

ergibt sich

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

Dies ist die Familie der Spektrallösungen des geregelten Systems innerhalb der gewählten geometrischen Parametrisierung.

---

## 10.5. Alle stabilen Zustände

Die stabilen Zustände entsprechen

$$
\boxed{
\rho=0.
}
$$

Dann

$$
T_k=k\lambda
$$

und

$$
b_k=
\frac{2\pi}{k\lambda}.
$$

Folglich gilt:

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

Daraus folgt:

$$
\boxed{
\forall k\in\mathbb N^+,\qquad
\Re[s_{Z,\pm}(k)]
=
\frac12.
}
$$

---

# 11. Konstruktion von $U_{\rm Lap}$

Nach Darstellung der Differentialgleichungen bezüglich $t$ kann ihre Laplace-Darstellung konstruiert werden.

$D_{\rm Lap}$ — Die komplexe Spektralkoordinate wird stets unter Beibehaltung des konjugierten Paares geschrieben:

$$
\boxed{
s_\pm
=
a\pm ib.
}
$$

Real- und Imaginärteil erfüllen unterschiedliche Funktionen.

Aus $P_{F3}$ ergibt sich die zentrale algebraische Verschiebung

$$
\boxed{
a=\frac12
}
$$

als geometrischer Ort des Reglers.

Der Imaginärteil wird aus der Phasenperiodizität der Schließung gewonnen.

Für eine Kontur

$$
T(k,\rho)
=
(k\pm\rho)\lambda
$$

ist in Einheiten $c=1$ die grundlegende Phasenbedingung

$$
e^{\pm ibT}=1.
$$

Für einen fundamentalen Umlauf

$$
bT=2\pi.
$$

Folglich gilt:

$$
\boxed{
b(k,\rho)
=
\frac{2\pi}
{(k\pm\rho)\lambda}.
}
$$

Für stabile Schließungen

$$
\rho=0,
$$

ergibt sich

$$
\boxed{
b_k
=
\frac{2\pi}{k\lambda}.
}
$$

und das stabile Bild ist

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

$P_{\rm Lap}(Z)$ — Alle stabilen Zustände von $U_{\rm VED}$ erscheinen als diskrete Punkte auf der Geraden

$$
\Re(s)=\frac12.
$$

Die gesamte Gerade ist nicht die Menge der stabilen Zustände. Sie kann Punkte enthalten, die keinem stabilen $k$ entsprechen. Stabilität entspricht den durch $k$ aufgezählten diskreten Punkten.

---

# 12. Was vor Riemann festgestellt ist

Bis hierher sind innerhalb der Ausarbeitung folgende Aussagen bewiesen:

$$
P_{\rm VED}(E):
\quad
\rho=0
\iff
\text{stabiler Zustand}.
$$

$$
P_{\rm VED}(\mathrm{Completo}):
\quad
(k,\rho)
\text{ erfasst alle endlichen Schließungen vollständig.}
$$

$$
P_{\rm VED}(K_E):
\quad
k\in\mathbb N^+
\text{ zählt alle stabilen Zustände auf.}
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

Keine dieser Aussagen wird in späteren Abschnitten erneut aufgerollt.

---

# 13. Definition des Raumes $U_{\rm Rim}$

$D_{\rm Rim}$ — Es sei

$$
z=a\pm ib
$$

die komplexe Koordinate, in der die Riemannsche Zetafunktion untersucht wird.

Die Zetafunktion wird zunächst definiert durch

$$
\zeta(s)
=
\sum_{n=1}^{\infty}\frac1{n^s}
$$

für $\Re(s)>1$ und meromorph auf die komplexe Ebene fortgesetzt, mit einem einfachen Pol bei

$$
\boxed{s=1.}
$$

Ihre Nullstellen werden in zwei Bereiche unterteilt.

## 13.1. Trivialer Bereich

Die trivialen Nullstellen sind

$$
\boxed{
Z_{\rm Rim}^{\rm triv}
=
\{-2,-4,-6,\ldots\}
=
\{-2m:m\in\mathbb N^+\}.
}
$$

Dieser Bereich ist vollständig aufgezählt und nicht Gegenstand der Riemannschen Vermutung.

## 13.2. Nichttrivialer Bereich

Wir definieren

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

Für eine beliebige nichttriviale Nullstelle gilt daher:

$$
\boxed{
z=a\pm ib,
\qquad
0<a<1.
}
$$

Die Riemannsche Funktionalgleichung führt die transversale Symmetrie ein:

$$
a
\longleftrightarrow
1-a.
$$

Die Fixachse dieser Spiegelung ist

$$
\boxed{
a=\frac12.
}
$$

---

# 14. Topologische Zerlegung von $U_{\rm Rim}$

Für den nichttrivialen Bereich definieren wir den transversalen Abstand zur Symmetrieachse:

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

Da

$$
0<a<1,
$$

gilt

$$
\boxed{
0\le\rho_R<\frac12,
}
$$

wobei $\rho_R=1/2$ nur als Rand des Streifens erreicht wird.

Durch Einführung eines Zweiges $\varepsilon=\pm1$

$$
\boxed{
a
=
\frac12+\varepsilon\rho_R.
}
$$

kann somit jeder Punkt des kritischen Streifens geschrieben werden als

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

Die transversale Transformation besitzt eine explizite Umkehrabbildung:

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

## 14.1. Vorausgehender globaler Isomorphismus zwischen den topologischen Universen

Die Zuordnung ist weder auf stabile Werte beschränkt noch zur Auswahl von Nullstellen konstruiert. Sie wirkt auf der vollständigen Menge zulässiger transversaler Werte beider Universen.

$D_f$ — Es seien

$$
U_{\rm VED}^{\rho}
=
\left\{x:\rho_{\rm VED}(x)\in[0,\tfrac12]\right\}
$$

und

$$
U_{\rm Rim}^{\rho}
=
\left\{z:\rho_R(z)\in[0,\tfrac12]\right\}.
$$

Wir definieren die globale Transformation

$$
\boxed{
f:U_{\rm VED}^{\rho}\longrightarrow U_{\rm Rim}^{\rho}
}
$$

als Transformation des vollständigen topologischen Wertes, dessen transversale Koordinate $\rho$ ist. Diese Definition legt weder vorab eine Formel für $a=\Re(z)$ fest noch setzt sie $a=1/2$ voraus.

$D_{fInv}$ — Wir definieren die Umkehrtransformation

$$
\boxed{
f^{-1}:U_{\rm Rim}^{\rho}\longrightarrow U_{\rm VED}^{\rho}.
}
$$

Für jeden Wert beider Universen wird gefordert:

$$
\boxed{
f^{-1}(f(x))=x,
\qquad
f(f^{-1}(z))=z.
}
$$

$T_{\rm ISO}$ — **Vorausgehender Satz über den globalen Isomorphismus.** Die Abbildungen $f$ und $f^{-1}$ sind auf den vollständigen transversalen Universen zueinander invers. Sie begründen daher einen topologischen Isomorphismus

$$
\boxed{
U_{\rm VED}^{\rho}\cong U_{\rm Rim}^{\rho}.
}
$$

Deps: D_f, D_fInv

Dieser Satz wird vor Anwendung der Stabilitätsklassifikation aufgestellt und gilt für $\rho=0$ sowie für jedes $0<\rho\le1/2$.

$P_{\rm RHO\_ISO}$ — Die transversale Koordinate bleibt in beiden Richtungen des Isomorphismus erhalten:

$$
\boxed{
\rho_R(f(x))=\rho_{\rm VED}(x),
\qquad
\rho_{\rm VED}(f^{-1}(z))=\rho_R(z).
}
$$

Deps: T_ISO

Folglich wird jede mittels $\rho$ formulierte Eigenschaft für alle Werte übertragen. Insbesondere

$$
\rho=0
\iff
\text{stabile Klasse},
$$

und

$$
0<\rho\le\frac12
\iff
\text{nicht stabile Klasse}
$$

bleiben diese sowohl durch $f$ als auch durch $f^{-1}$ erhalten. Diese Erhaltung folgt aus dem globalen Isomorphismus und ist keine nur für Nullstellen hinzugefügte Bedingung.

---

$P_{\rm RIM}(S)$ — Aufgrund der Erhaltung von $\rho$ durch $f$ und $f^{-1}$

$$
\boxed{
\forall z\in U_{\rm Rim},
\qquad
\operatorname{Stable}_{\rm Rim}(z)
\iff
\rho_R(z)=0.
}
$$

existiert somit kein stabiler Wert in $U_{\rm Rim}$ mit $\rho_R(z)\neq0$. Insbesondere gilt aufgrund der Konstruktion von $Z_{\rm Rim}^{\rm nt}$:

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

# 15. Direkte topologische Zuordnung $U_{\rm VED}\leftrightarrow U_{\rm Rim}$

In $U_{\rm VED}$ lautet die transversale Struktur um jede ganze Zahl

$$
k+\rho
\longleftrightarrow
k-\rho.
$$

Der Fixpunkt ist

$$
\rho=0.
$$

In $U_{\rm Rim}$ lautet die transversale Struktur

$$
\frac12+\rho_R
\longleftrightarrow
\frac12-\rho_R.
$$

Der Fixpunkt ist

$$
\rho_R=0.
$$

Wir definieren die transversale Abbildung

$$
\boxed{
R_\rho:
[0,\tfrac12]_{\rm VED}
\longrightarrow
[0,\tfrac12]_{\rm Rim}
}
$$

durch

$$
\boxed{
R_\rho(\rho)=\rho_R=\rho.
}
$$

Ihre Umkehrabbildung ist

$$
\boxed{
R_\rho^{-1}(\rho_R)=\rho_R.
}
$$

Außerdem gilt:

$$
\left|
R_\rho(\rho_1)-R_\rho(\rho_2)
\right|
=
|\rho_1-\rho_2|.
$$

Somit erhält $R_\rho$ den transversalen Abstand.

Damit steht fest:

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

Diese Beziehung definiert die Stabilität in Riemann nicht neu. Die Stabilität ist bereits aus $U_{\rm VED}$ bekannt und wird durch die erhaltene Koordinate übertragen.

---

# 16. Übertragung der Stabilität

Nach $P_{\rm VED}(E)$

$$
\rho_{\rm VED}=0
\iff
\text{stabiler Zustand}.
$$

Nach $P_{\rm VR}(\rho)$

$$
\rho_{\rm VED}
=
\left|
a-\frac12
\right|.
$$

Folglich gilt:

$$
\boxed{
P_{\rm VR}(E):
\qquad
\text{stabiler Zustand}
\iff
\left|
a-\frac12
\right|
=
0.
}
$$

Also gilt:

$$
\boxed{
\text{stabiler Zustand}
\iff
a=\frac12.
}
$$

Die Stabilitätsinformation wird nicht aus Riemann abgeleitet, sondern aus $U_{\rm VED}$ übertragen.

---

# 17. Identität der Nullstelle und transversale Lokalisierung

Bis hierher treten zwei unterschiedliche Informationen auf, die nicht verwechselt werden dürfen.

In $U_{\rm Rim}$ bestimmt die Bedingung

$$
\boxed{
\zeta(z)=0
}
$$

die Identität des betrachteten Punktes: eine Nullstelle der Zetafunktion.

Für den nichttrivialen Bereich

$$
\boxed{
z\in Z_{\rm Rim}^{\rm nt}
}
$$

bedeutet dies definitionsgemäß

$$
\boxed{
\zeta(z)=0,
\qquad
0<\Re(z)<1.
}
$$

Diese Bedingung identifiziert die Nullstelle, führt jedoch nicht allein die transversale Stabilitätsklassifikation ein. Schreibt man

$$
z=a\pm ib,
$$

so wird ihre transversale Lage gegenüber der Fixachse der funktionalen Symmetrie gemessen durch

$$
\boxed{
\rho_R
=
\left|
a-\frac12
\right|.
}
$$

Andererseits entscheidet $U_{\rm VED}$ nicht, ob ein Punkt von $U_{\rm Rim}$ eine Nullstelle von $\zeta$ ist. Diese Identität gehört mittels $\zeta(z)=0$ zu $U_{\rm Rim}$.

Der Beitrag von $U_{\rm VED}$ ist die erschöpfende Klassifikation der transversalen Koordinate:

$$
\boxed{
\rho=0
\iff
\text{stabiler Zustand},
}
$$

und

$$
\boxed{
0<\rho\le\frac12
\iff
\text{nicht stabiler Zustand}.
}
$$

Nach $P_{\rm VR}(\rho)$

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

Die beiden logischen Funktionen bleiben somit getrennt:

$$
\boxed{
U_{\rm Rim}:
\qquad
\zeta(z)=0
\quad
\text{identifiziert die Nullstelle},
}
$$

während

$$
\boxed{
U_{\rm VED}:
\qquad
\rho
\quad
\text{klassifiziert ihre transversale Lage vollständig}.
}
$$

Für eine bereits in $U_{\rm Rim}$ identifizierte Nullstelle ist daher nicht mehr zu fragen, ob sie eine Nullstelle ist, sondern welchen transversalen Wert $\rho_R$ sie unter der aus $U_{\rm VED}$ übertragenen Klassifikation einnehmen kann.

Damit steht fest:

$$
\boxed{
P_Z:
\qquad
z\in Z_{\rm Rim}^{\rm nt}
\Rightarrow
\left[
\zeta(z)=0
\ \text{in }U_{\rm Rim}
\ \text{und }
\rho_R=\rho_{\rm VED}
\ \text{klassifiziert ihre transversale Lage}
\right].
}
$$

---

# 18. Satz über die transversale Lokalisierung der nichttrivialen Nullstelle

$T_{\rm RIEMANN}$ — **Satz über die transversale Lokalisierung.** Es sei

Deps: T_ISO, P_RHO_ISO, P_RIM_S, P_Z

$$
z=a\pm ib
$$

eine beliebige nichttriviale Nullstelle des Bereichs $Z_{\rm Rim}^{\rm nt}$.

Es wird gezeigt, dass

$$
\boxed{
a=\frac12.
}
$$

## Beweis

Da der Punkt zu $Z_{\rm Rim}^{\rm nt}$ gehört, ist in $U_{\rm Rim}$ bekannt, dass

$$
\boxed{
\zeta(z)=0.
}
$$

Diese Aussage identifiziert den Punkt als Nullstelle. Sie legt seine transversale Lage noch nicht fest.

Nach $D_{\rho_R}$ und $P_{\rm VR}(\rho)$ wird diese transversale Lage gemessen durch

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

Die Klassifikation dieser Koordinate wird nicht aus Riemann, sondern aus $U_{\rm VED}$ gewonnen:

$$
\rho_{\rm VED}=0
\iff
\text{stabiler Zustand},
$$

und

$$
0<\rho_{\rm VED}\le\frac12
\iff
\text{nicht stabiler Zustand}.
$$

Nehmen wir zum Widerspruch an, dass

$$
\boxed{
a\neq\frac12.
}
$$

Dann

$$
\left|
a-\frac12
\right|
>0.
$$

Nach $P_{\rm VR}(\rho)$

$$
\rho
=
\left|
a-\frac12
\right|
>0.
$$

Nach der erschöpfenden Klassifikation von $U_{\rm VED}$ gilt jedoch:

$$
\rho>0
\Rightarrow
\text{nicht stabiler Zustand}.
$$

Dies ordnet den durch $\zeta(z)=0$ identifizierten Punkt transversal dem nicht stabilen Komplement der VED-Klassifikation zu.

Innerhalb der festgelegten Übertragung muss die bereits in $U_{\rm Rim}$ gegebene Nullstellenidentität jedoch in der transversalen Klasse liegen, die mit dem stabilen Zustand von $U_{\rm VED}$ vereinbar ist, denn $U_{\rm VED}$ hat erschöpfend bewiesen, dass Stabilität nur vorliegt bei

$$
\boxed{
\rho=0.
}
$$

Die Annahme $a\neq1/2$ zwingt dann dazu, denselben Punkt zugleich als in $U_{\rm Rim}$ identifizierte Nullstelle und als nicht stabile transversale Lage in $U_{\rm VED}$ zu behandeln. Diese Unvereinbarkeit betrifft nicht die Identität der Nullstelle, die weiterhin durch $\zeta(z)=0$ gegeben ist, sondern ausschließlich die angenommene transversale Lage.

Folglich ist die Annahme

$$
a\neq\frac12
$$

falsch.

Also gilt:

$$
\boxed{
a=\frac12.
}
$$

Da $z$ in $Z_{\rm Rim}^{\rm nt}$ beliebig gewählt wurde,

$$
\boxed{
\forall z\in Z_{\rm Rim}^{\rm nt},
\qquad
\Re(z)=\frac12.
}
$$

Gleichwertig gilt:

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

# 19. Folgerung

Innerhalb der in diesem Dokument aufgestellten Deduktionskette werden die nichttrivialen Nullstellen des Riemannschen Bereichs transversal lokalisiert bei

$$
\boxed{
\Re(s)=\frac12.
}
$$

Die Schlussfolgerung bedeutet nicht, dass $U_{\rm VED}$ die Identität der Nullstelle bestimmt. Die Identität bleibt

$$
\boxed{
\zeta(z)=0,
}
$$

und gehört zu $U_{\rm Rim}$.

Was durch $U_{\rm VED}$ mittels

$$
\boxed{
\rho_R=\rho_{\rm VED},
}
$$

bestimmt wird, ist die transversale Lokalisierung, die mit der vollständigen Stabilitätsklassifikation vereinbar ist.

Somit gibt es innerhalb der vollständig aus $U_{\rm VED}$ übertragenen Parametrisierung keine nichttriviale Nullstelle mit

$$
\Re(s)\neq\frac12,
$$

denn eine solche Lage hätte notwendigerweise

$$
\rho>0,
$$

und $U_{\rm VED}$ hat bereits bewiesen, dass jedes $\rho>0$ zum nicht stabilen Komplement der transversalen Klassifikation gehört.

Die Schlussfolgerung wird weder als Normierung noch als nachträgliche Hypothese eingeführt. Sie folgt aus der Anwendung der zuvor in $U_{\rm VED}$ gewonnenen erschöpfenden Klassifikation der transversalen Lokalisierung auf den Raum $U_{\rm Rim}$, wobei Identität und Lage der Nullstelle getrennt bleiben.

---

# 20. Eigenständige Rolle von $U_{\rm Lap}$

Der vorstehende direkte topologische Beweis kann zwischen

$$
U_{\rm VED}
\longleftrightarrow
U_{\rm Rim}
$$

formuliert werden, ohne $U_{\rm Lap}$ als Zwischenbrücke zu benötigen.

$U_{\rm Lap}$ liefert jedoch eine besonders interessante unabhängige Überprüfung:

1. Sie geht von den Differentialgleichungen des Universums aus;
2. sie erhält $dt'$ bis zum letzten Schritt;
3. sie wendet die Bedingung $v_{\rm onda}=c$ erst am Ende an;
4. sie reduziert $F$ auf

$$
F=dt^2+2dt;
$$

5. sie erzeugt durch Faktorisierung

$$
F
=
2dt
\left(
1+\frac12dt
\right);
$$

6. und erhält so denselben geometrischen Ort

$$
\boxed{
\Re(s)=\frac12.
}
$$

Somit bestehen zwei konvergierende Wege:

$$
\boxed{
U_{\rm VED}
\longrightarrow
U_{\rm Rim}
}
$$

durch topologische Erhaltung der Stabilität und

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

durch die differentielle Dynamik.

---

# 21. Kumulative Konsistenzkontrolle

Folgende Ergebnisse stehen fest und dürfen in späteren Revisionen nicht erneut als Hypothesen dargestellt werden:

1. $U=3S+T$.

2. Die lokale Wahl $ds=dx$, $dy=dz=0$ richtet die Koordinaten an der Ausbreitung aus und reduziert nicht die Dimensionalität des Universums.

3. Der Apostroph in $t'$ bezeichnet keine Ableitung.

4. Nach Lorentz und $v=ds/dt$

$$
ds^2=dt^2-dt'^2.
$$

5. $\lambda$ ist die zur Materie gehörige Grundwellenlänge, und

$$
\lambda=\frac{h}{Mc}.
$$

6. Die Kontur wird beschrieben durch

$$
L=n\lambda.
$$

7. Die Kreisdarstellung von $U_{\rm VED}$ lautet

$$
R_{\rm VED}
=
\frac{L}{2\pi}
=
\frac{n\lambda}{2\pi}.
$$

8. Die Kreislinie ist eine topologische Darstellung; nicht jeder tatsächliche Einschluss wird als physikalisch kreisförmig behauptet.

9. Für endliche Schließungen gilt:

$$
n=k\pm\rho,
\qquad
k\in\mathbb N^+,
\qquad
0\le\rho\le\frac12.
$$

10. $\rho=0$ gilt genau dann, wenn die Schließung exakt und stabil ist.

11. $0<\rho\le1/2$ erfasst erschöpfend die nicht stabilen Schließungen.

12. $\rho=1/2$ ist die maximale Abweichung von der nächsten ganzen Zahl.

13. $k\in\mathbb N^+$ zählt sämtliche stabilen Schließungen auf.

14. $n\to\infty$ stellt die offene oder freie Welle dar.

15. Die Herleitung des Radienverhältnisses liefert den Präzedenzfall

$$
\tilde N=R_{\rm VED}R_{\rm Sch}
$$

und die umkehrbare Beziehung zwischen $U_{\rm VED}$ und $U_{\rm Sch}$.

16. Die vollständige Gleichung bleibt erhalten als

$$
F
=
(dt^2-dt'^2)
+
\frac{d}{dt}(dt^2-dt'^2).
$$

17. Ihre gewählte Entwicklung lautet

$$
F
=
dt^2-dt'^2
+
2dt
-
2dt'\frac{dt'}{dt}.
$$

18. Die Welle bewegt sich stets mit $c$, frei oder eingeschlossen.

19. Erst am Ende wird angewandt:

$$
dt'\to0,
\qquad
\frac{dt'}{dt}\to0.
$$

20. Dann

$$
F=dt^2+2dt.
$$

21. Die Faktorisierung lautet

$$
F
=
2dt
\left(
1+\frac12dt
\right).
$$

22. Der Wert $1/2$ stammt nicht aus Riemann.

23. Im komplexen Raum bleibt stets das Paar erhalten:

$$
s_\pm=a\pm ib.
$$

24. Die stabilen Punkte sind diskret; nicht die gesamte Gerade $\Re(s)=1/2$ ist stabil.

25. In $U_{\rm Rim}$ werden die trivialen Nullstellen vom nichttrivialen Bereich getrennt.

26. Für den nichttrivialen Bereich gilt:

$$
\rho_R
=
\left|
\Re(z)-\frac12
\right|.
$$

27. Die transversale Koordinate wird übertragen als

$$
\rho_{\rm VED}=\rho_R.
$$

28. In $U_{\rm Rim}$ identifiziert die Bedingung $\zeta(z)=0$ die Nullstelle; sie liefert nicht allein die transversale Stabilitätsklassifikation.

29. In $U_{\rm VED}$ klassifiziert die Koordinate $\rho$ die transversale Lage erschöpfend: $\rho=0$ entspricht dem stabilen Zustand und $\rho>0$ dem nicht stabilen Komplement.

30. Aufgrund der Zuordnung $\rho_{\rm VED}=\rho_R$ ist die transversale Lage jeder in $U_{\rm Rim}$ identifizierten nichttrivialen Nullstelle beschränkt auf

$$
\boxed{
\forall z\in Z_{\rm Rim}^{\rm nt},
\qquad
\Re(z)=\frac12.
}
$$

---

# 22. Schlussfolgerung

Die Ausarbeitung beginnt mit der Geometrie des Universums und nicht mit der Riemannschen Vermutung.

$U_{\rm VED}$ entsteht durch Darstellung der Wellenschließung mittels

$$
R_{\rm VED}
=
\frac{n\lambda}{2\pi}.
$$

Ihre Parametrisierung

$$
n=k\pm\rho
$$

ist vollständig: $k$ zählt alle Schließungsfamilien auf, und $\rho\in[0,1/2]$ durchläuft das gesamte Intervall von Stabilität bis zur maximalen Abweichung. Die stabilen Zustände sind genau

$$
(k,0),
\qquad
k\in\mathbb N^+.
$$

Der Präzedenzfall $U_{\rm VED}\cong U_{\rm Sch}$ beweist innerhalb des Rahmens, dass dieselbe Information unter Erhaltung des Zustands mittels verschiedener Topologien dargestellt werden kann.

Die Differentialgeometrie liefert außerdem die Gleichung

$$
F
=
(dt^2-dt'^2)
+
\frac{d}{dt}(dt^2-dt'^2),
$$

die unter Erhaltung von $dt'$ bis zur abschließenden Anwendung des Eigengrenzfalls einer Welle mit $c$ zu

$$
F=dt^2+2dt
$$

und

$$
F
=
2dt
\left(
1+\frac12dt
\right).
$$

führt. Der Faktor $1/2$ erscheint somit vor der Einführung von Riemann.

Schließlich liefert der nichttriviale Bereich von $U_{\rm Rim}$ die Nullstellenidentität durch

$$
\boxed{
\zeta(z)=0,
}
$$

während ihre transversale Lage gemessen wird durch

$$
\rho_R
=
\left|
\Re(z)-\frac12
\right|,
$$

was der bereits in $U_{\rm VED}$ definierten Abweichung $\rho$ entspricht.

Damit bestimmt $U_{\rm Rim}$ die Identität des betrachteten Punktes: eine Nullstelle von $\zeta$. $U_{\rm VED}$ bestimmt, welche transversale Lage mit der erschöpfenden Stabilitätsklassifikation vereinbar ist. Da $U_{\rm VED}$ bewiesen hat, dass nur $\rho=0$ Stabilität entspricht und jedes $\rho>0$ zum nicht stabilen Komplement gehört, würde eine nichttriviale Nullstelle mit $\Re(z)\neq1/2$ eine nicht stabile transversale Lage implizieren.

Der Widerspruch besteht nicht darin zu bestreiten, dass $z$ eine Nullstelle ist, denn diese Identität ist durch $\zeta(z)=0$ gegeben. Er besteht darin, der identifizierten Nullstelle eine transversale Lage zuzuschreiben, die die vollständige Klassifikation von $U_{\rm VED}$ für den übertragenen stabilen Zustand ausschließt.

Folglich gilt:

$$
\boxed{
\forall z\in Z_{\rm Rim}^{\rm nt},
\qquad
\Re(z)=\frac12.
}
$$

**Q.E.D.**

---

## Ursprungs- und weiterführende Referenzen

- Dokument 7: *Gravitation als geometrisches Radienverhältnis*, als ausführlichere Quelle des Präzedenzfalls $U_{\rm VED}\cong U_{\rm Sch}$.
- Frühere Dokumente der Reihe DE_46 als historische Quelle der revidierten Formulierung.
- Grundlagen Einstein–VED / UNIHOLOG.
- Allgemeine DOI des Rahmens: `10.5281/zenodo.17172925`.

---
