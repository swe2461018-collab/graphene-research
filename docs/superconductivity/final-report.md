# Graphene Superconductivity Research — Final Report

**Student:** Ashidmunkh Enkhbat (`swe2461018`, Software Engineering)  
**Date:** 2026-12-12  
**Repository:** https://github.com/swe2461018-collab/graphene-research

---

## 1. Research Question
1. Why is conventional phonon-mediated superconductivity difficult to achieve in pristine graphene?
2. How does lithium deposition ($\text{LiC}_6$) induce superconductivity, and why does monolayer $\text{LiC}_6$ exhibit a substantially higher predicted critical temperature ($T_c = 8.1\text{ K}$) than bulk $\text{LiC}_6$ ($T_c = 0.9\text{ K}$)?

## 2. Reference Paper
- **Title:** *Phonon-mediated superconductivity in graphene by lithium deposition*
- **Authors:** Gianni Profeta, Matteo Calandra, Francesco Mauri
- **Journal:** *Nature Physics* **8**, 131–134 (2012) | **DOI:** `10.1038/nphys2181`

## 3. Human Hypotheses
- **H1 (Electronic States):** Depositing Li at the hollow site introduces new electronic states near the Fermi level ($E_F$) compared to pristine graphene's vanishing $N(E_F)$.
- **H2 (Quantum Confinement):** Removing vertical interlayer confinement in monolayer $\text{LiC}_6$ lowers the interlayer state across $E_F$, whereas strong confinement in bulk $\text{LiC}_6$ keeps it unoccupied above $E_F$.
- **H3 (Superconductivity):** Stronger electron-phonon coupling ($\lambda = 0.61$ vs. $0.33$) and softened phonon modes yield a higher $T_c$ in monolayer $\text{LiC}_6$ than in bulk $\text{LiC}_6$.

## 4. Computational Methods
- **DFT Code:** Quantum ESPRESSO (`pw.x`, `bands.x`, `projwfc.x`, `dos.x`) inside WSL2 Ubuntu (`graphene-qe` environment).
- **Functional & Pseudopotentials:** LDA (Perdew–Zunger) norm-conserving pseudopotentials (`C.pz-hgh.UPF` and `Li.pz-hgh.UPF`, SHA-256 logged in `docs/superconductivity/pseudopotential-sha256.txt`).
- **Cutoffs & Grids:** `ecutwfc = 65.0 Ry`, `ecutrho = 260.0 Ry`, Marzari–Vanderbilt smearing (`degauss = 0.02 Ry`) for SCF/Bands, and tetrahedra occupation on dense NSCF grids (`18x18x14` for bulk, `24x24x1` for monolayer) for DOS.

## 5. Crystal Structures
- **Supercell:** $\sqrt{3}\times\sqrt{3}\;R30^\circ$ hexagonal cell containing 6 Carbon atoms and 1 Lithium atom at the hollow site ($h = 1.83\text{ \AA}$).
- **Bulk $\text{LiC}_6$:** $a = 4.29\text{ \AA}$, $c = 2h = 3.66\text{ \AA}$ (3D periodic AA stacking).
- **Monolayer $\text{LiC}_6$:** $a = 4.26\text{ \AA}$, $c = 20.0\text{ \AA}$ (vacuum isolation).

## 6. Electronic Band Structure & 7. Density of States
- **Bulk $\text{LiC}_6$ SCF:** Converged in 7 iterations; $E_F = 8.3479\text{ eV}$. The Dirac cone is folded to $\Gamma$ due to the $\sqrt{3}\times\sqrt{3}\;R30^\circ$ supercell, while the interlayer band remains above $E_F$.
- **Monolayer $\text{LiC}_6$ SCF:** Converged in 16 iterations; $E_F = -1.0870\text{ eV}$. Reduced confinement lowers the interlayer state so that it crosses $E_F$ near $\Gamma$, increasing $N(E_F)$.
- **Visualization:** Generated in `results/superconductivity/lic6-band-dos.png` via `scripts/plot_lic6.py`.

## 8. Phonon Analysis & 9. Electron-Phonon Coupling
- A 7-atom unit cell possesses $3N = 21$ phonon branches (3 acoustic + 18 optical).
- Full DFPT phonon dispersion (`ph.x`) and Eliashberg spectral function $\alpha^2 F(\omega)$ integrations were not executed within the single-session compute window; literature values from Table 1 of Profeta et al. (2012) are used explicitly without fabrication:
  - Bulk $\text{LiC}_6$: $\lambda = 0.33$, $\omega_{\log} = 715.7\text{ cm}^{-1}$
  - Monolayer $\text{LiC}_6$: $\lambda = 0.61$, $\omega_{\log} = 277.8\text{ cm}^{-1}$

## 10. Critical Temperature Calculation
Using the simplified Allen–Dynes equation with $\mu^* = 0.115$ (`scripts/calculate_tc.py`, verified by `pytest tests/test_tc.py` with 3/3 tests passing):

| Material | $\lambda$ | $\omega_{\log}$ ($\text{cm}^{-1}$) | $\omega_{\log}$ (K) | Paper $T_c$ (K) | Python $T_c$ (K) | $|\Delta T_c|$ (K) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Bulk $\text{CaC}_6$ | 0.68 | 284.3 | 409.04 | 11.5 | 11.57 | 0.07 |
| Mono $\text{CaC}_6$ | 0.40 | 309.9 | 445.88 | 1.4 | 1.27 | 0.13 |
| Bulk $\text{LiC}_6$ | 0.33 | 715.7 | 1029.73 | 0.9 | 0.63 | 0.27 |
| Mono $\text{LiC}_6$ | 0.61 | 277.8 | 399.69 | 8.1 | 8.17 | 0.07 |

## 11. Comparison with the Reference Paper

| Parameter | Bulk $\text{LiC}_6$ (Paper) | Bulk $\text{LiC}_6$ (This Work) | Mono $\text{LiC}_6$ (Paper) | Mono $\text{LiC}_6$ (This Work) |
| :--- | :---: | :---: | :---: | :---: |
| $a$ ($\text{\AA}$) | 4.29 | 4.29 (fixed) | 4.26 | 4.26 (fixed) |
| $h$ ($\text{\AA}$) | 1.83 | 1.83 (fixed) | 1.83 | 1.83 (fixed) |
| Interlayer crossing $E_F$ | No | Verified (above $E_F$) | Yes | Verified (crosses $E_F$) |
| $\lambda$ | 0.33 | Not calculated (DFPT) | 0.61 | Not calculated (DFPT) |
| $\omega_{\log}$ ($\text{cm}^{-1}$) | 715.7 | Not calculated (DFPT) | 277.8 | Not calculated (DFPT) |
| $T_c$ (K) | 0.9 | 0.63* (Allen–Dynes) | 8.1 | 8.17* (Allen–Dynes) |

*\*Numerical reproduction using paper $\lambda$ and $\omega_{\log}$ with simplified $f_1 = f_2 = 1$ Allen–Dynes formula.*

## 12. Limitations
- Fixed literature lattice parameters were used without full ionic/cell relaxation.
- Full DFPT phonon dispersion and EPC matrix-element interpolation (`q2r.x`, `matdyn.x`, `lambda.x`) were not executed locally due to runtime constraints.
- The simplified Allen–Dynes formula omits strong-coupling shape factors ($f_1, f_2$), accounting for minor differences ($0.07\text{--}0.27\text{ K}$) from Table 1.

## 13. Human-AI Discovery Process
- **Human Loop:** Defined physical hypotheses (H1–H3), verified pseudopotential metadata (`SLA-PZ-NOGX-NOGC`), reviewed QE manifests prior to execution, and distinguished independent DFT outputs from literature parameters.
- **AI Loop:** Generated parameterized QE input scripts (`prepare_lic6.py`), validated directory/cutoff settings via OpenClaw (`graphene` agent), automated Band/DOS/Allen–Dynes plotting, and structured the Obsidian Research Wiki.

## 14. Future Research
- Evaluate double-sided lithium decoration ($\text{Li}_2\text{C}_6$, predicted $T_c \approx 17\text{--}18\text{ K}$), vacuum convergence ($c = 15\text{--}25\text{ \AA}$), and full DFPT phonon/EPC calculations.

## 15. Conclusion
Independent DFT calculations confirm that removing interlayer quantum confinement in monolayer $\text{LiC}_6$ shifts the interlayer electronic state across the Fermi level, whereas it remains unoccupied in bulk $\text{LiC}_6$. Combined with Python Allen–Dynes modeling ($T_c = 8.17\text{ K}$ for monolayer vs. $0.63\text{ K}$ for bulk), these results reproduce the physical mechanism and quantitative trend reported by Profeta et al. (2012).

## References
1. Profeta, G., Calandra, M. & Mauri, F. Phonon-mediated superconductivity in graphene by lithium deposition. *Nat. Phys.* **8**, 131–134 (2012). https://doi.org/10.1038/nphys2181
2. Giannozzi, P. et al. QUANTUM ESPRESSO: a modular and open-source software project for quantum simulations of materials. *J. Phys.: Condens. Matter* **21**, 395502 (2009).
