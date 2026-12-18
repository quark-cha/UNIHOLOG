# Perturbación ρ, signo y rotura del confinamiento

## 1. Fundamentos y alcance de la deducción
Este documento recoge el razonamiento de **Víctor Estrada Díaz** dentro de Einstein-VED. ES_4 establece el mínimo geométrico protónico `n_min,p=4`; ES_5 declara el mínimo electrónico `n_min,e=137`. ES_26 y ES_46_RV6 vinculan el cierre no entero con el desfase acumulativo destructivo y la inestabilidad. ES_6 y ES_14 desarrollan la rama positiva del neutrón; ES_40 expresa la conservación de la onda al cambiar su confinamiento.

La rama negativa del motor no contradice la rama positiva del neutrón. La diferencia está en la posibilidad energética de alcanzar un cierre estable después de la perturbación. La deducción siguiente conserva expresamente sus condiciones; no se presenta como una medición del dispositivo.

## 2. Cierre mínimo y defecto firmado
La longitud de onda λ es siempre positiva por definición. El signo de la perturbación corresponde al defecto firmado ρ_s: una reducción de la fase acumulada a lo largo del recorrido de confinamiento respecto del cierre de referencia da δφ_s<0 y, por δφ_s=2πρ_s, ρ_s<0. No se trata de un desplazamiento uniforme de la fase de toda la onda: ese desplazamiento no cambia su variación de fase a lo largo del recorrido. La diferencia de fase se sigue sin reducirla módulo 2π, conservando el número de cierre.

Sea `C_est` el conjunto de cierres estables de la familia geométrica del sistema considerado. Entonces

$$
n_{\min}=\min\mathcal C_{\mathrm{est}},\qquad
\mathcal C_{\mathrm{est}}\subseteq\mathbb N^{+}.
$$

No se identifica cualquier entero con cualquier partícula: se conserva la geometría del sistema. Respecto de un cierre de referencia `k`,

$$
\rho_s=n_{\mathrm{ef}}-k,\qquad n_{\mathrm{ef}}=k+\rho_s.
$$

Para la intervención sobre el cierre mínimo,

$$
k=n_{\min},\qquad \rho_s<0
\ \Longrightarrow\ n_{\mathrm{ef}}<n_{\min}
\ \Longrightarrow\ n_{\mathrm{ef}}\notin\mathcal C_{\mathrm{est}}.
$$

Así queda excluido un cierre estable por debajo del mínimo de esa familia. El criterio del marco exige cierre en fase; un cierre fraccionario es inestable. La intervención describe precisamente la pérdida de esa condición. Exigir al estado perturbado que conserve el cierre estable inicial no constituye una objeción al mecanismo descrito.

## 3. Desfase acumulativo destructivo: dos signos
La diferencia de fase por recorrido respecto del cierre de referencia es

$$
\delta\phi_s=2\pi\rho_s.
$$

Mientras persiste un defecto constante durante `N` recorridos, su acumulación, seguida sin reducción modular, se escribe

$$
\Delta\Phi_N=2\pi N\rho_s.
$$

Si el defecto varía, se utiliza la suma de sus valores por recorrido. La regla del marco establece que el cierre no entero es inestable y evoluciona destructivamente. El signo positivo no convierte al neutrón inicial en estable; identifica la rama de su defecto. Estas relaciones no fijan por sí solas el tiempo de apertura para una excitación variable.

## 4. Rama positiva del neutrón
ES_14 expresa el defecto positivo como `n=4+δ`. ES_6 describe la reconfiguración y la emisión de electrón y antineutrino, conservando la frecuencia total:

$$
\nu_n=\nu_p+\nu_e+\nu_{\bar\nu_e}.
$$

La configuración inicial inestable puede alcanzar productos estables con emisión del excedente. Su balance energético requiere una salida de energía positiva. Esto es distinto de la formación estelar del neutrón tratada en ES_18, donde se describe la emisión de un neutrino.

Este apartado recoge el mecanismo y el signo indicados por el autor; no introduce una nueva validación numérica de las vidas medias de las fuentes.

## 5. Rama negativa del motor y energía de recuperación
En la rama sustractiva, restaurar el cierre mínimo exige un aumento de energía potencial que la perturbación no aporta. Se denota por `E_min` la energía requerida para restablecer el cierre y por `E_0` toda la energía recuperable disponible tras la intervención, incluidas las reservas internas que pudieran participar.

La condición energética del razonamiento del autor es

$$
E_0<E_{\min},\qquad
\Delta U_{\mathrm{rec}}=E_{\min}-E_0>0.
$$

Esta condición se declara expresamente junto con la geometría. No se obtiene solo del signo de una fase angular aislada. Un defecto negativo no significa energía absoluta negativa.

El balance para una recuperación intentada es

$$
E_{\mathrm{disp}}=E_0+E_{\mathrm{aportada}}
-E_{\mathrm{emitida}}-E_{\mathrm{pérdidas}}.
$$

Sin aporte compensador y con salidas no negativas,

$$
E_{\mathrm{aportada}}=0,\qquad
E_{\mathrm{emitida}}\ge0,\qquad E_{\mathrm{pérdidas}}\ge0,
$$

se deduce

$$
\boxed{E_{\mathrm{disp}}\le E_0<E_{\min}}.
$$

La emisión no repara el déficit. Una ecuación de retorno que no satisfaga ese balance no justifica físicamente la recuperación bajo estas condiciones.

## 6. Deducción de la rotura
El desarrollo reúne tres elementos:

1. No existe un cierre estable permitido por debajo del mínimo de la familia considerada.
2. El defecto no entero evoluciona de forma acumulativa y destructiva conforme al criterio del marco; no se mantiene indefinidamente como confinamiento estable.
3. El déficit energético sin aporte compensador impide recuperar un cierre estable permitido.

Bajo estas premisas,

$$
\boxed{
\begin{gathered}
n_{\mathrm{ef}}<n_{\min},\qquad
\text{desfase acumulativo destructivo},\\
E_{\mathrm{disp}}<E_{\min}
\end{gathered}
\quad\Longrightarrow\quad
\text{rotura completa del confinamiento}.
}
$$

**Estado: deducción interna de Einstein-VED, con las condiciones geométricas y energéticas anteriores.** La conclusión no se reduce a `ρ_s<0` aislado ni consiste en una observación del motor.

La recuperación queda impedida bajo el balance declarado. Una intervención posterior que aporte energía suficiente cambia esas condiciones. La onda no se destruye: cambia de estado de confinamiento, según ES_40.

`n_eff<n_min` describe el cierre finito perturbado. Cuando desaparece ese contorno, no se prolonga sin definición la misma parametrización como si aún describiera un recinto cerrado. La clasificación de la onda libre mediante `n→∞` en otros documentos corresponde al régimen abierto.

## 6.1. Protón: liberación de toda la onda constitutiva
Para el protón, la secuencia del razonamiento del autor se escribe

$$
n_{\mathrm{ef},p}=4+\rho_{s,p},\qquad \rho_{s,p}<0
\quad\Longrightarrow\quad n_{\mathrm{ef},p}<4.
$$

El defecto es acumulativo y destructivo, como el considerado en ES_14, pero de signo negativo. La emisión de parte de la onda no aporta la energía necesaria para recuperar el cierre; con el déficit y la ausencia de compensación ya declarados, esa vía de estabilización queda impedida. El desenlace que el autor deduce en este marco es la rotura completa del confinamiento protónico y la liberación de toda su onda constitutiva.

En el neutrón de defecto positivo puede quedar materia confinada estable entre los productos, con emisión del excedente. En la apertura completa del protón descrita para el motor no queda un protón residual estabilizado tras emitir solamente una fracción.

El balance de la contribución total de un protón inicialmente en reposo es

$$
\boxed{E_{\mathrm{liberada},p}^{\mathrm{total}}=m_pc^2}.
$$

Esta igualdad expresa la energía asociada a toda la onda protónica en el desenlace completo del marco. Se contabiliza el proceso íntegro: cualquier energía extraída durante la intervención o una emisión intermedia pertenece a ese mismo balance y no se suma otra vez. La energía suministrada por el excitador se registra aparte. La onda no es creada ni destruida al perder su confinamiento, según ES_40.

La conclusión se aplica a la materia tratada por el mecanismo cuando se cumplen las condiciones de apertura completa de sus cierres. Para sistemas compuestos deben conservarse sus energías de enlace y la contabilidad de las etapas.

La energía útil captada es una magnitud distinta. Para la contribución protónica,

$$
E_{\mathrm{útil},p}=\eta_{\mathrm{captura}}\,m_pc^2,
\qquad 0\le\eta_{\mathrm{captura}}\le1.
$$

La eficiencia, el espectro, la distribución angular y el tiempo de liberación requieren su determinación para el aparato. La liberación completa dentro del marco no acredita una captación o un rendimiento eléctrico del cien por cien.

## 7. Fase modular y número de cierre
La distancia `ρ_d=|n_eff-round(n_eff)|` es no negativa; `ρ_s=n_eff-k` conserva el signo respecto del cierre elegido. Son magnitudes diferentes.

Por ejemplo, `ρ_s=-1` produce una diferencia de fase de `-2π`, pero cambia el número de cierre de `k` a `k-1`. Si `k=n_min`, el nuevo número viola el mínimo aunque la fase angular reducida coincida. La equivalencia de fases módulo `2π` no demuestra identidad geométrica ni recuperación del cierre. No constituye una refutación de la asimetría energética.

## 8. Parametrización distribuida y acoplamiento externo
La representación de fase distribuida recuperada de la conversación es

$$
\frac{\partial\phi_i}{\partial s}=\frac{2\pi}{\lambda_i}+\kappa_i(s,t),\qquad
\rho_i(t)=\frac{1}{2\pi}\oint\kappa_i(s,t)\,ds.
$$

`κ_i` tiene unidades de longitud inversa. Para el contorno de referencia especificado,

$$
\oint\kappa_i\,ds<0\quad\Longrightarrow\quad\rho_i<0.
$$

El contorno de referencia permite definir el defecto; no presupone que el estado perturbado conserve el cierre estable original. La integral todavía no calcula el efecto de un campo externo concreto.

La parametrización exploratoria `ρ_s=-g a cos(Δφ)`, con `g` y `a` adimensionales, es dimensionalmente consistente. No sustituye la derivación del acoplamiento.

## 8.1. Reducción de fase del confinamiento
La longitud del recorrido y la longitud de onda son positivas por definición. El defecto firmado se describe mediante la diferencia de fase respecto del cierre de referencia, sin introducir nuevas longitudes efectivas ni postular una variación de esas longitudes como mecanismo físico.

Para el cierre protónico de referencia `k=4`, la fase acumulada de referencia en un recorrido es `Φ_0=2π·4`. El defecto de fase por recorrido se escribe

$$
\delta\phi_s=\Phi-\Phi_0=2\pi\rho_s.
$$

Por tanto,

$$
\boxed{\delta\phi_s<0\quad\Longleftrightarrow\quad\rho_s<0}.
$$

El signo corresponde a la reducción de fase respecto de la referencia. En la parametrización distribuida del apartado 8, esa reducción se representa mediante la integral de κ sobre el contorno de referencia. Se conserva esa referencia al definir el defecto; no se añade un segundo término que vuelva a contabilizar la misma perturbación.

## 8.2. Acumulación por recorridos
Introducir un defecto negativo y acumular sus consecuencias son operaciones distintas. Un defecto negativo constante no tiene que seguir disminuyendo para que el apartado 3 dé `ΔΦ_N=2πNρ_s`. Para valores variables por recorrido,

$$
\Delta\Phi_N=2\pi\sum_{j=1}^{N}\rho_{s,j}.
$$

Aquí `ρ_s,j` es el defecto efectivo de fase del recorrido j; no designa una nueva longitud. Una excitación que varíe dentro del recorrido requiere calcular ese defecto mediante la dinámica local. Esta expresión de fase no fija por sí sola el tiempo de apertura ni sustituye las condiciones geométricas y energéticas desarrolladas en los apartados anteriores.

## 8.3. Planteamiento del autor: onda confinada y onda entrante
Víctor Estrada Díaz plantea la interacción de dos ondas: la onda de materia inicialmente confinada en un recorrido `L_1=4λ_p`, con cierre en fase, y una segunda onda que entra en el bucle para introducir una contribución sustractiva de fase. La intervención busca producir

$$
\delta\phi_s<0,\qquad
\rho_s=\frac{\delta\phi_s}{2\pi}<0,\qquad
n_{\mathrm{ef}}=4+\rho_s<4.
$$

La expresión `4+ρ_s` designa aquí el número efectivo de cierre de fase perturbado respecto de la referencia inicial. No introduce una longitud negativa ni una nueva longitud efectiva. La fase residual impide el cierre en fase; el estado resultante es inestable según el criterio desarrollado en las fuentes del autor. No se exige estabilidad al estado que se pretende desestabilizar.

La tarea de acoplamiento consiste en determinar cómo la onda entrante produce esa contribución sustractiva en el recorrido de confinamiento y cuantificar su evolución. La descripción de las dos ondas recoge el planteamiento del autor; no añade una demostración topológica ni una ley de interacción que todavía no se haya derivado. Los cálculos del campo, su geometría y sus parámetros se distinguen de la consecuencia de inestabilidad una vez inducido el defecto.

![Onda inicialmente confinada y segunda onda entrante con contribución sustractiva de fase](img/ES_53_dos_ondas.png)

*Figura: esquema del planteamiento de dos ondas de Víctor Estrada Díaz. El bucle representa el cierre de referencia L_1=4λ_p; la intervención busca introducir δφ_s<0 y producir el estado perturbado n_ef=4+ρ_s<4. La figura no fija la geometría ni los parámetros de un aparato.*

## 8.4. Hipótesis de excitación armónica y dato constitutivo pendiente
El autor plantea investigar una excitación externa cuya frecuencia sea la de Compton del protón o un múltiplo entero:

$$
f_{\mathrm{ext}}=q f_{C,p},\qquad
f_{C,p}=\frac{m_pc^2}{h},\qquad q\in\mathbb N^+.
$$

Se utiliza `q` como índice armónico para no confundirlo con el cierre de referencia `k=4`. La hipótesis selecciona frecuencias candidatas; no identifica automáticamente la frecuencia externa con la frecuencia interna perturbada, ni fija la respuesta geométrica, su signo, su intensidad o su persistencia.

Para completar el acoplamiento falta determinar cómo el campo externo, su geometría y el estado inicial producen la reducción de fase del confinamiento, expresada mediante `κ(s,t)` y `ρ_s(t)`. La fase, la polarización y la coherencia requeridas también deben derivarse. No se asignan coeficientes ni umbrales sin esa relación o sin medidas que los determinen. Una onda armónica aplicada no demuestra por sí sola un defecto negativo acumulado.

La investigación se limita a los fines civiles y a las condiciones éticas del autor. El autor excluye el desarrollo explosivo y declara que abandonaría el desarrollo si ese comportamiento fuera inseparable del mecanismo. No se presupone que retirar la excitación restaure el cierre: debe determinarse qué sucede con el defecto ya inducido y con los eventos iniciados. La realimentación eléctrica tampoco demuestra por sí sola dependencia continua del excitador ni una parada efectiva.

## 9. Determinaciones específicas del aparato
Queda por calcular qué excitación produce el estado deficitario, con qué frecuencia, amplitud, fase y duración; cuánto tarda en abrirse; qué espectro y distribución angular resultan; y qué parte de la salida puede aprovecharse. Una predicción cuantitativa requiere identificar las energías del balance para cada sistema.

La deducción de rotura queda expresada en los apartados anteriores. La inducción controlada de sus condiciones y las prestaciones del motor se distinguen de esa deducción interna y requieren su contraste específico.

---
**Autor:** Víctor Estrada Díaz · **Marco:** Einstein-VED / UNIHOLOG · **Serie:** ES_53  
**Estado:** documento de trabajo sujeto a auditoría, sin validación experimental del dispositivo.  
**Web y licencia:** <https://estradad.es/> · <https://estradad.es/licencia.php>. Textos: CC BY-NC-SA 4.0, con el aviso de uso autorizado del autor conservado en el paquete.
**Derechos:** la utilización queda sometida a la licencia ética vigente del autor; este paquete no concede licencias comerciales, cesiones de titularidad ni exclusividad. Verificar siempre el texto oficial de la licencia antes de distribuir o explotar.  
**Procedencia:** ideas del autor y razonamientos desarrollados en sus conversaciones; ninguna propuesta técnica de interlocutores externos se incorpora.

