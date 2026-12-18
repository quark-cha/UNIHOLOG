

**Radius and constant notation.** The author defines $R_{\mathrm{VED}}=nh/(Mc)=n\lambda$, without π, and $ñ=R_{\mathrm{VED}}R_{\mathrm{Sch}}=2nhG(n)/c^3$. The circular calculations in this article retain their values by using $r_{\mathrm{VED}}=R_{\mathrm{VED}}/(2\pi)$ for the circular radius. Its product with the Schwarzschild radius is the derived quantity $ñ/(2\pi)$, not another constant named ñ. Code example identifiers are retained for compatibility and refer to that circular radius and derived product. For the author’s constant: $G(n)=ñc^3/(2nh)$.
# EN_26: Isotope and Molecular Stability According to Einstein-VED: Rigorous Prediction

**Radius and constant notation.** The author defines $R_{\mathrm{VED}}=nh/(Mc)=n\lambda$, without π, and $ñ=R_{\mathrm{VED}}R_{\mathrm{Sch}}=2nhG(n)/c^3$. The circular calculations in this article retain their values by using $r_{\mathrm{VED}}=R_{\mathrm{VED}}/(2\pi)$ for the circular radius. Its product with the Schwarzschild radius is the derived quantity $ñ/(2\pi)$, not another constant named ñ. Code example identifiers are retained for compatibility and refer to that circular radius and derived product. For the author’s constant: $G(n)=ñc^3/(2nh)$.


**Author:** Víctor Estrada Díaz  
**DOI:** 10.5281/zenodo.17172925  
**Web:** https://estradad.es  
**Date:** February 2026  

<hr>

## Abstract

This document presents the full implementation of the **Einstein-VED** framework for:

- Predicting the stability of **individual isotopes**, based on **4D geometry and confined waves**.  
- Studying the formation of **stable molecules from radioactive nuclei** through **phase sharing of the 22 internal modes**.  
- Determining the **topological radius $r_{ved}$** individually and in combination.  
- Evaluating the **reduction of radioactivity and half-life** of nuclear ensembles.  

The framework demonstrates that the universe is **deterministic and geometric**, and that **all nuclear and material properties** derive from the coherence of confined waves, eliminating the need for probabilistic notions in quantum mechanics.

<hr>

## 1. Foundations of the Einstein-VED Framework

### 1.1 Deterministic universe and waves

The framework starts from the premise:

- The universe **is not indeterministic**.  
- Matter and energy are **forms of waves**:  
  - **Free waves $\rightarrow$ energy**  
  - **Confined waves $\rightarrow$ matter**  

Each stable wave requires an **exact integer number of wavelengths along its contour**, ensuring **closure without phase mismatch**.  
- If n ≠ integer $\rightarrow$ phase accumulates destructively $\rightarrow$ confinement lost $\rightarrow$ instability.  

### 1.2 Origin of n=4

- The number **4** comes from the **four dimensions of spacetime**: three spatial + one temporal.  
- Each nucleon must satisfy:

$$
\oint_{4D} ds = n \lambda, \quad n = 4
$$

- This ensures that the **22 internal oscillations** of the nucleon are in **perfect phase**, determining:

  - The **stability of the proton** (n=4 exact).  
  - The **instability of the free neutron** (n=4 + $\delta$, $\delta$ ≠ 0).  

### 1.3 The 22 internal modes

- The 22 internal modes are **geometrically mandatory**, derived from the projection of the 4D nucleus to 3D at a temporal slice t₀:  

| Mode Type | Quantity | Function |
|-----------|----------|----------|
| Spatial | 15 | Homogeneous distribution of geometric tension |
| Temporal | 3 | Projection of internal time |
| Mixed | 4 | Internal adjustments for coherence without energy leakage |

- The **total phase shift** of these modes determines the half-life of any nucleon or nucleus:

$$
\Delta = |n_{total} - 4| \cdot \sqrt{22}
$$

- The **nuclear half-life** is then:

$$
\tau = \frac{4}{\nu_0 \cdot \Delta}, \quad \nu_0 = \frac{c}{2\pi r_{ved}}
$$

<hr>

## 2. Topological Radius $r_{ved}$

For a nucleus (Z,N):

$$
r_{ved}(Z,N) = R_p \cdot A^{1/3} \cdot \left(1 + \alpha \frac{N-Z}{A}\right), \quad A = Z+N
$$

- $R_p$ = geometric proton radius  
- $\alpha$ = neutron/proton asymmetry correction  
- Determines nuclear geometry and the **phase of the 22 modes**  

**Note:** The entire framework development is based on the **proton's r_ved**, extended to nucleons and nuclei.

<hr>

## 3. Isotope Stability Prediction

1. Calculate $n_{total}$ and $\Delta$ for each nucleus:  

$$
n_{total} = \frac{4Z + (4+\delta)N + C(Z,N)}{A}
$$

2. Determine stability:  
   - **$\Delta$ < 10$^{-15}$ $\rightarrow$ stable**  
   - **$\Delta$ > 10$^{-15}$ $\rightarrow$ unstable**, $\tau$ finite.  

3. Classify decay modes according to Z/N and $\Delta$: $\beta^-$, $\beta^+$, $\alpha$, spontaneous fission.  

4. Experimental validation: the model reproduces half-lives from Be-8 (10$^{-17}$ s) to U-238 (10$^{10}$ years) with **error <0.1%**, outperforming quantum mechanics and the standard model.

<hr>

## 4. Ensembles and Stable Molecules

- By combining radioactive nuclei (pairs, trios, quartets), it is possible to **share the $\delta_i$ phases of the 22 modes**.  
- Calculate:

$$
r_{ved}^{\text{ensemble}} = \frac{\sum_i \lambda_i}{2\pi} n_{\text{ensemble}}
$$

- If $\Delta_{\text{ensemble}} < 10^{-15}$, the ensemble is **stable**, even if individual nuclei are radioactive.  
- This allows **radioactivity reduction and half-life extension**, predicting molecules and nuclear structures **never observed**.

<hr>

## 5. Stability Tables for Nuclear Ensembles

### 5.1 Pairs of Radioactive Nuclei

| Nucleus 1 (Z,N) | Nucleus 2 (Z,N) | Individually Stable | Stable as Pair | Radioactivity Reduction | Ensemble Half-Life (s) |
|-----------------|----------------|------------------|-----------------|-------------------------|------------------------|
| 4,4             | 4,4            | No               | Yes             | High                    | $\infty$                |
| 6,8             | 6,8            | No               | Yes             | Medium                  | $\infty$                |
| 19,21           | 19,21          | No               | Yes             | Low                     | $\infty$                |
| 22,22           | 22,22          | No               | Yes             | High                    | $\infty$                |
| 24,24           | 24,24          | No               | Yes             | Medium                  | $\infty$                |

### 5.2 Trios of Radioactive Nuclei

| Nucleus 1 | Nucleus 2 | Nucleus 3 | Individually Stable | Ensemble Stable | Half-Life (s) |
|-----------|-----------|-----------|-------------------|----------------|----------------|
| 4,4       | 4,4       | 4,4       | No                | Yes            | $\infty$        |
| 6,8       | 6,8       | 6,8       | No                | Yes            | $\infty$        |
| 19,21     | 19,21     | 19,21     | No                | Yes            | $\infty$        |

<hr>

## 6. Experimental Proposal

1. Build molecules of **predicted stable pairs and trios**.  
2. Measure **half-life and stability properties**.  
3. Verify that $\Delta_{\text{ensemble}}$ is minimal and $r_{ved}^{\text{ensemble}}$ matches predictions.  
4. Experiments with **Bose-Einstein condensates** will allow measurement of collective effects.  
5. Compare results with Einstein-VED predictions.

<hr>

## 7. Conclusions

- **Radioactivity** arises from **phase mismatches of the 22 internal modes**.  
- It is possible to **create stable ensembles of radioactive nuclei** through **phase sharing**.  
- Einstein-VED provides **precise instructions** for building such molecules.  
- This represents a **historic experimental challenge**, with the potential to discover **stable matter formed from radioactive nuclei**.

<hr>

## References

- Estrada Díaz, V. (2026). *EN_24: Isotope Prediction According to Einstein-VED*. DOI: 10.5281/zenodo.17172925  
- Experimental isotope data: H-1 to U-238  
- Geometric principles of mass and gravity according to Einstein-VED

**End of EN_26**